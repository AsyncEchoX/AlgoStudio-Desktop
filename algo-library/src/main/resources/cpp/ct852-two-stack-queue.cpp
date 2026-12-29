class Solution {
public:
    struct MyQueue { // @5
        stack<int> inbox; // @6
        stack<int> outbox; // @7

        void push(int x) { // @9
            inbox.push(x); // @10
        }

        void prepare() { // @13
            if (outbox.empty()) { // @14
                while (!inbox.empty()) { // @15
                    int x = inbox.top(); inbox.pop(); // @16
                    outbox.push(x); // @17
                }
            }
        }

        int pop() { // @22
            prepare(); // @23
            int x = outbox.top(); outbox.pop(); // @24
            return x; // @25
        }

        int peek() { // @28
            prepare(); // @29
            return outbox.top(); // @30
        }

        bool empty() { // @33
            return inbox.empty() && outbox.empty(); // @34
        }
    };

    vector<string> simulate(const vector<string>& ops) { // @38
        MyQueue q; // @39
        vector<string> ans; // @40
        for (int i = 0; i < int(ops.size()); i++) { // @41
            const string& cmd = ops[i]; // @42
            if (cmd == "push") { // @43
                q.push(stoi(ops[++i])); // @44
            } else if (cmd == "pop") { // @45
                ans.push_back(to_string(q.pop())); // @46
            } else if (cmd == "peek") { // @47
                ans.push_back(to_string(q.peek())); // @48
            } else { // @49
                ans.push_back(q.empty() ? "true" : "false"); // @50
            }
        }
        return ans; // @53
    }
};
%%
auto a=in.words();
in.check(a.size()<=64,"最多 64 个词元");
int count=0;
for(int i=0;i<int(a.size());i++){
    string cmd=a[i];
    if(cmd=="push"){in.check(++i<int(a.size()),"缺少参数"); in.integer(a[i]); count++;}
    else if(cmd=="pop" || cmd=="peek"){in.check(count>0,"空队列"); if(cmd=="pop") count--;}
    else in.check(cmd=="empty","未知指令");
}
return s.simulate(a);
