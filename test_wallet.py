from btth import (
    Wallet,
    InvalidAmountError,
    InsufficientBalanceError
)

def test_deposit_success():
    wallet = Wallet()
    wallet.deposit(500000)
    assert wallet.get_balance() == 500000

def test_transfer_insufficient_balance():
    wallet = Wallet()
    try:
        wallet.transfer("0987654321", 500000)
        assert False
    except InsufficientBalanceError:
        assert True

def test_invalid_amount():
    wallet = Wallet()
    try:
        wallet.deposit(-1000)
        assert False
    except InvalidAmountError:
        assert True