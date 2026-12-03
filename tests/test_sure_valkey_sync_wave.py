import unittest
from pathlib import Path

ROOT = Path(__file__).parents[1]


class SureValkeySyncWave(unittest.TestCase):
    def test_wait_for_first_consumer_pvc_shares_valkey_deployment_wave(self):
        pvc = (ROOT / "apps/60-services/sure/base/valkey-pvc.yaml").read_text()
        deployment = (ROOT / "apps/60-services/sure/base/valkey-deployment.yaml").read_text()
        overlay = (ROOT / "apps/60-services/sure/overlays/prod/kustomization.yaml").read_text()

        self.assertIn('argocd.argoproj.io/sync-wave: "11"', pvc)
        self.assertIn('components:', overlay)
        self.assertIn('sync-wave/wave-11', overlay)
        self.assertIn('claimName: sure-valkey-data', deployment)


if __name__ == "__main__":
    unittest.main()
