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
            while (!aux.empty() && aux.back()>x) { // @30
                int value=aux.back(); // @31
                aux.pop_back(); // 读出后移除已取元素。
                data.push_back(value); // @32
            }
            data.push_back(x); // @34
        }
        void pop() { // @36
            while (!aux.empty()) { // @37
                int value=aux.back(); // @38
                aux.pop_back(); // 读出后移除已取元素。
                data.push_back(value); // @39
            }
            if (!data.empty()) { // @41
                data.pop_back(); // @42
            }
        }
        int peek() { // @45
            while (!aux.empty()) { // @46
                int value=aux.back(); // @47
                aux.pop_back(); // 读出后移除已取元素。
                data.push_back(value); // @48
            }
            return data.empty()?-1:data.back(); // @50
        }
        bool isEmpty() { // @52
            return data.empty() && aux.empty(); // @53
        }
    };
};
%%
auto ops=in.words(); in.check(ops.size()<=32,"至多 32 项操作。"); for(const auto& op:ops) if(op!="pop" && op!="empty" && op!="peek") in.integer(op); return s.simulate(ops);
