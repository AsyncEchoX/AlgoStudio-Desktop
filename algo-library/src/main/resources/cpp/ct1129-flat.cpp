class Solution {
public:
    vector<int> simulate(int cap,const vector<vector<int>>& ops) { // @5
        StackOfPlates st(cap); // @6
        vector<int> out; // @7
        for (const auto& op:ops) { // @8
            if (op[0]==1) { // @9
                st.push(op[1]); // @10
            } else if (op[0]==2) { // @11
                out.push_back(st.pop()); // @12
            } else { // @13
                out.push_back(st.popAt(op[1])); // @14
            }
        }
        return out; // @17
    }
    struct StackOfPlates { // @19
        int cap; // @20
        vector<int> items; // @21
        vector<int> ends; // @22
        StackOfPlates(int capacity) { // @23
            cap=capacity; // @24
        }
        void push(int x) { // @26
            if (cap>0) { // @27
                int k=ends.size(); // @28
                int start=k<2?0:ends[k-2]; // @29
                if (k==0 || int(items.size())-start==cap) { // @30
                    ends.push_back(items.size()); // @31
                }
                items.push_back(x); // @33
                ends.back()=items.size(); // @34
            }
        }
        int pop() { // @37
            return popAt(int(ends.size())-1); // @38
        }
        int popAt(int i) { // @40
            if (i<0 || i>=int(ends.size())) { // @41
                return -1; // @42
            }
            int start=i==0?0:ends[i-1]; // @44
            int pos=ends[i]-1; // @45
            int value=items[pos]; // @46
            items.erase(items.begin()+pos); // 删除目标项后紧缩数组。
            for (int j=i;j<int(ends.size());j++) { // @47
                ends[j]--; // @48
            }
            if (pos==start) { // @50
                ends.erase(ends.begin()+i); // @51
            }
            return value; // @53
        }
    };
};
%%
int cap=in.range(in.num(),0,20);
auto ops=in.grid();
in.check(ops.size()<=40,"至多四十项。");
for(const auto& op:ops){
    in.check(op.size()==2,"每行两个数。");
    in.range(op[0],1,3);
    if(op[0]==2) in.range(op[1],0,0);
    if(op[0]==3) in.range(op[1],0,1000000);
}
return s.simulate(cap,ops);
