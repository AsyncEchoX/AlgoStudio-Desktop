class Solution {
public:
    int poorPigs(int buckets, int die, int total) { // @5
        int rounds = total / die; // @6
        int pigs = 0; // @7
        int capacity = 1; // @8
        int states = rounds + 1; // @9
        while (capacity < buckets) { // @10
            pigs += 1; // @11
            capacity *= states; // @12
        }
        return pigs; // @14
    }
};
%%
int b=in.range(in.num(),1,1000);
int d=in.range(in.num(),1,100);
int t=in.range(in.num(),d,100);
return s.poorPigs(b,d,t);
