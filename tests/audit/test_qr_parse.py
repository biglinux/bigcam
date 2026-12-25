import pytest

from ui.qr_dialog import QrType, parse_qr

NANO = "nano_3t6k35gi95xu6tergt6p69ck76ogmitsa8mnijtpxm9fkcm736xtoncuohr3"


@pytest.mark.parametrize("data", [f"nano:{NANO}?amount=1000000000000000000000000000000",
                                  f"nano://{NANO}", f"NANO:{NANO}"])
def test_nano_payment_codes_give_the_bare_address(data):
    result = parse_qr(data)
    assert result.qr_type is QrType.CRYPTO
    assert result.details == {"address": NANO, "coin": "nano"}
