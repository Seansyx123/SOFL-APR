import static org.junit.Assert.*;
import org.junit.Test;

/**
 * Demo tests generated from the SOFL spec (atm_withdraw).
 * This is a minimal example to show the artifact format.
 */
public class WithdrawSpecTests {

    static class WithdrawResult {
        int balance;
        int dailyUsed;
        int dailyLimit;
        int newBal;
        WithdrawResult(int b, int u, int l, int n) { balance=b; dailyUsed=u; dailyLimit=l; newBal=n; }
    }

    // Replace this stub with the actual implementation under test.
    static WithdrawResult withdraw(int balance, int dailyUsed, int dailyLimit, int amount) {
        // This placeholder follows the postcondition for valid inputs.
        return new WithdrawResult(balance - amount, dailyUsed + amount, dailyLimit, balance - amount);
    }

    @Test
    public void valid_withdraw() {
        int balance = 100;
        int dailyUsed = 10;
        int dailyLimit = 50;
        int amount = 20;
        assertTrue(amount > 0);
        assertTrue(amount <= balance);
        assertTrue(dailyUsed + amount <= dailyLimit);

        WithdrawResult r = withdraw(balance, dailyUsed, dailyLimit, amount);
        assertEquals(balance - amount, r.balance);
        assertEquals(dailyUsed + amount, r.dailyUsed);
        assertEquals(dailyLimit, r.dailyLimit);
        assertEquals(r.balance, r.newBal);
    }

    @Test
    public void invalid_amount_exceeds_balance() {
        int balance = 10;
        int dailyUsed = 0;
        int dailyLimit = 100;
        int amount = 11;
        assertFalse(amount <= balance);
        // In a real setting, the implementation may reject, throw, or return an error value.
    }
}
