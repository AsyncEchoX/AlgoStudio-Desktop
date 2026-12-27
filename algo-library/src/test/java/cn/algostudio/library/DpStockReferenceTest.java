package cn.algostudio.library;

import java.util.*;
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class DpStockReferenceTest {
    /** Enumerate complete buy/sell day pairs, including the choice to stop trading. */
    private static int schedules(int[] prices,int start,int limit,int fee,int cooldown) {
        if (limit==0 || start+1>=prices.length) return 0;
        int best=0;
        for(int buy=start;buy<prices.length;buy++) {
            for(int sell=buy+1;sell<prices.length;sell++) {
                int profit=prices[sell]-prices[buy]-fee;
                int next=schedules(prices,sell+1+cooldown,limit-1,fee,cooldown);
                best=Math.max(best,profit+next);
            }
        }
        return best;
    }

    private static void check(String id,int[] prices,int limit,int fee,int cooldown) throws Exception {
        String input=Arrays.toString(prices);
        if(id.equals("stock-k"))input+="\n"+limit;
        if(id.equals("stock-fee"))input+="\n"+fee;
        String actual=Catalog.get(id).algorithm().run(input).result();
        assertEquals(Integer.toString(schedules(prices,0,limit,fee,cooldown)),actual,id+" "+input);
    }

    @Test void allTransactionPoliciesAgreeWithScheduleEnumeration() throws Exception {
        Random rd=new Random(188_309_714L);
        for(int trial=0;trial<82;trial++) {
            int[] p=rd.ints(rd.nextInt(10),0,16).toArray();
            check("stock-once",p,1,0,0);
            check("stock-unlimited",p,p.length,0,0);
            check("stock-two",p,2,0,0);
            check("stock-k",p,rd.nextInt(6),0,0);
            check("stock-cooldown",p,p.length,0,1);
            check("stock-fee",p,p.length,rd.nextInt(8),0);
        }
    }

    @Test void extremeDailyMovementAndFee() throws Exception {
        int[] prices={0,10_000_000,0,10_000_000,0,10_000_000,0,10_000_000};
        check("stock-k",prices,10,0,0);
        check("stock-two",prices,2,0,0);
        check("stock-unlimited",prices,8,0,0);
        check("stock-cooldown",prices,8,0,1);
        check("stock-fee",prices,8,10_000_000,0);
        assertThrows(IllegalArgumentException.class,
            () -> Catalog.get("stock-k").algorithm().run("1 2 3\n-1"));
        assertThrows(IllegalArgumentException.class,
            () -> Catalog.get("stock-fee").algorithm().run("1 2 3\n-1"));
    }
}
