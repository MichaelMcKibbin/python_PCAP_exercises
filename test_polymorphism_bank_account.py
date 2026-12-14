import contextlib
import io
import unittest


with contextlib.redirect_stdout(io.StringIO()):
    from polymorphism_bank_account import BankAccount, SavingsAccount


class BankAccountTests(unittest.TestCase):
    def test_deposit_reports_opening_and_new_balances(self):
        account = BankAccount("123", 100)
        output = io.StringIO()

        with contextlib.redirect_stdout(output):
            account.deposit(50)

        self.assertEqual(account.get_balance(), 150)
        self.assertEqual(
            output.getvalue(),
            "Opening Balance 1: 100 Deposited 50. New balance: 150\n",
        )

    def test_interest_reports_only_interest_transaction(self):
        account = SavingsAccount("987654321", 1600, 5)
        output = io.StringIO()

        with contextlib.redirect_stdout(output):
            account.apply_interest()

        self.assertEqual(account.get_balance(), 1680.0)
        self.assertEqual(
            output.getvalue(),
            "Opening Balance 3: 1600\n"
            "Account 987654321: Interest of 80.0 applied. New balance: 1680.0\n",
        )

    def test_zero_interest_does_not_report_invalid_deposit(self):
        account = SavingsAccount("123", 100, 0)
        output = io.StringIO()

        with contextlib.redirect_stdout(output):
            account.apply_interest()

        self.assertEqual(account.get_balance(), 100)
        self.assertEqual(
            output.getvalue(),
            "Opening Balance 3: 100\n"
            "Account 123: Interest of 0.0 applied. New balance: 100\n",
        )

    def test_negative_interest_is_not_applied(self):
        account = SavingsAccount("123", 100, -5)
        output = io.StringIO()

        with contextlib.redirect_stdout(output):
            account.apply_interest()

        self.assertEqual(account.get_balance(), 100)
        self.assertEqual(
            output.getvalue(),
            "Opening Balance 3: 100\nInterest amount must not be negative.\n",
        )


if __name__ == "__main__":
    unittest.main()
