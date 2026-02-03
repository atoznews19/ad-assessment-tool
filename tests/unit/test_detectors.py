from src.detectors.claims_detector import ClaimsDetector
from src.models.target import Target

def test_claims_detector_positive():
    detector = ClaimsDetector()
    target = Target(headline="100% Guaranteed Profit", body="Best ever", raw_input="...")
    result = detector.analyze(target)
    
    # Check if it detected absolute claims
    assert "absolute" in str(result.findings)
    assert result.severity == "high"

def test_claims_detector_negative():
    detector = ClaimsDetector()
    target = Target(headline="Regular Audit", body="Checking stuff", raw_input="...")
    result = detector.analyze(target)
    
    assert len(result.findings) == 0
    assert result.severity == "info"
