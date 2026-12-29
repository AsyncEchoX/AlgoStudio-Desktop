class Solution {
public:
    vector<int> simulate(const vector<string>& ops) { // @5
        SortedStack st; // @6
        vector<int> out; // @7
        for (int i=0;i<int(ops.size());i++) { // @8
            string op=ops[i]; // @9
            if (op=="pop") { // @10
                st.pop(); // @11
            } else if (op=="peek") { // @12
                out.push_back(st.peek()); // @13
            } else if (op=="empty") { // @14
                out.push_back(st.isEmpty()?1:0); // @15
            } else { // @16
                st.push(stoi(op)); // @17
            }
        }
        return out; // @20
    }
    struct SortedStack { // @22
        vector<int> data; // @23
        vector<int> aux; // @24
        void push(int x) { // @25
            while (!data.empty() && data.back()<x) { // @26
                int value=data.back(); // @27
                data.pop_back(); // 读出后移除已取元素。
                aux.push_back(value); // @28
            }
            data.push_back(x); // @30
            while (!aux.empty()) { // @31
                int value=aux.back(); // @32
                aux.pop_back(); // 读出后移除已取元素。
                data.push_back(value); // @33
            }
        }
        void pop() { // @36
            if (!data.empty()) { // @37
                data.pop_back(); // @38
            }
        }
        int peek() { // @41
            return data.empty()?-1:data.back(); // @42
        }
        bool isEmpty() { // @44
            return data.empty() && aux.empty(); // @45
        }
    };
};
%%
auto ops=in.words(); in.check(ops.size()<=32,"至多 32 项操作。"); for(const auto& op:ops) if(op!="pop" && op!="empty" && op!="peek") in.integer(op); return s.simulate(ops);
