"""Credential-free receipt admission regressions; no real provider requests."""
from __future__ import annotations
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("hf_space_receipt",ROOT/"scripts/hf_space_receipt.py")
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)

SPACE="SZLHOLDINGS/ayllu"; REPO="szl-holdings/ayllu"; SOURCE="a"*40; BEFORE="b"*40; CREATED="c"*40

def manifest(**kwargs):
    return {"hf_commit_oid":CREATED,"hf_repo":SPACE,"github_repo":REPO,"ref":SOURCE,
            "unresolved_sources":[],"files_deployed":75,"pruned":[],**kwargs}

class Fake:
    def __init__(self,health=200,sha=CREATED,history=None):
        self.calls=[];self.health=health;self.sha=sha;self.history=history
    def __call__(self,url):
        self.calls.append(url)
        if url.endswith("/revision/main"):
            return 200,json.dumps({"sha":CREATED}).encode()
        if "/commits/main" in url:
            data=self.history if self.history is not None else [{"id":CREATED,"title":"source "+SOURCE}]
            return 200,json.dumps(data).encode()
        if url.endswith("/healthz"):
            return self.health,b"{}"
        return 200,json.dumps({"runtime":{"stage":"RUNNING","sha":self.sha}}).encode()

class ReceiptTests(unittest.TestCase):
    def receipt(self,fake,*,m=None,deploy="success",download="success",before=BEFORE):
        return R.build_receipt(fake,manifest=m if m is not None else manifest(),deploy_result=deploy,
            manifest_download_result=download,space=SPACE,github_repo=REPO,source_sha=SOURCE,
            hub_oid_before=before,run_url="synthetic",auth="PAT",lock="synthetic",poll_seconds=0,
            now=lambda:"synthetic")
    def test_failed_upstream_matching_old_live_never_probes(self):
        for value in ("failure","cancelled","skipped","",None,"anything","SUCCESS"):
            with self.subTest(value=value):
                f=Fake();r=self.receipt(f,deploy=value,before=CREATED)
                self.assertEqual("FAIL",r["verdict"])
                self.assertIn("UPSTREAM_DEPLOY_NOT_SUCCESS",r["failures"])
                self.assertIsNone(r["created_oid"])
                self.assertIsNone(r["hub_oid"])
                self.assertFalse(r["provider_observation_attempted"])
                self.assertFalse(r["new_commit"])
                self.assertEqual([],f.calls)
    def test_failed_manifest_download_never_probes(self):
        for value in ("failure","cancelled","skipped","unknown",None):
            with self.subTest(value=value):
                f=Fake();r=self.receipt(f,download=value)
                self.assertEqual("FAIL",r["verdict"]);self.assertIn("DEPLOY_MANIFEST_DOWNLOAD_NOT_SUCCESS",r["failures"])
                self.assertEqual([],f.calls)
    def test_bad_manifest_no_probes(self):
        for m in ([], "bad", {},manifest(hf_commit_oid="0"*40),manifest(hf_repo="unknown"),
                  manifest(github_repo="unknown"),manifest(ref="z"),manifest(unresolved_sources=["missing"])):
            with self.subTest(m=m):
                f=Fake();r=self.receipt(f,m=m)
                self.assertEqual("FAIL",r["verdict"]);self.assertFalse(r["provider_observation_attempted"])
                self.assertEqual([],f.calls)
    def test_invalid_prior_hash(self):
        f=Fake();r=self.receipt(f,before="0"*40)
        self.assertEqual("FAIL",r["verdict"]);self.assertEqual([],f.calls)
    def test_positive_new_and_noop(self):
        for before in (BEFORE,CREATED):
            f=Fake();r=self.receipt(f,before=before)
            self.assertEqual("PASS",r["verdict"],r["failures"])
            self.assertTrue(r["provider_observation_attempted"])
            self.assertEqual(before!=CREATED,r["new_commit"])
            self.assertTrue(r["hub_oid_equals_created_oid"])
            self.assertGreaterEqual(len(f.calls),3)
    def test_provider_stale_or_unhealthy(self):
        with patch.object(R.time,"sleep",lambda _:None):
            for f in (Fake(health=503),Fake(sha=BEFORE),Fake(history={})):
                r=self.receipt(f);self.assertEqual("FAIL",r["verdict"])
                self.assertTrue(r["provider_observation_attempted"])
    def test_cli_failure_receipt_without_manifest_or_network(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp);f=Fake()
            rc=R.main(["receipt","--manifest",str(p/"missing.json"),"--deploy-result","failure",
                "--manifest-download-result","skipped","--space",SPACE,"--github-repo",REPO,
                "--source-sha",SOURCE,"--hub-oid-before",BEFORE,"--auth","PAT","--lock","synthetic",
                "--out",str(p/"receipt.json"),"--summary",str(p/"summary.md")],fetch=f)
            r=json.loads((p/"receipt.json").read_text())
            self.assertEqual(1,rc);self.assertEqual("FAIL",r["verdict"]);self.assertEqual([],f.calls)
            self.assertIn("UPSTREAM_DEPLOY_NOT_SUCCESS",(p/"summary.md").read_text())
    def test_cli_corrupt_manifest_produces_failure_artifact(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp);f=Fake();(p/"m.json").write_text("{",encoding="utf-8")
            rc=R.main(["receipt","--manifest",str(p/"m.json"),"--deploy-result","success",
                "--manifest-download-result","success","--space",SPACE,"--github-repo",REPO,
                "--source-sha",SOURCE,"--hub-oid-before",BEFORE,"--auth","PAT","--lock","synthetic",
                "--out",str(p/"receipt.json")],fetch=f)
            self.assertEqual(1,rc);self.assertEqual("FAIL",json.loads((p/"receipt.json").read_text())["verdict"])
            self.assertEqual([],f.calls)
    def test_workflow_uses_actual_upstream_and_step_outcome(self):
        txt=(ROOT/".github/workflows/hf-space.yml").read_text()
        self.assertIn("${{ needs.deploy.result }}",txt)
        self.assertIn("${{ steps.deploy-manifest.outcome }}",txt)
        self.assertIn("continue-on-error: true",txt)
        self.assertIn('--deploy-result "$DEPLOY_RESULT"',txt)
        self.assertIn('--manifest-download-result "$MANIFEST_DOWNLOAD_RESULT"',txt)
        self.assertIn("if: always()",txt)
if __name__=="__main__":unittest.main()
