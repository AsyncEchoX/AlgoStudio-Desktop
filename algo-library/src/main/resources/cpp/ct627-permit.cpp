class Solution {
public:
    string printInOrder(vector<int>& order) { // @5
        int n = int(order.size()); // @6
        vector<string> words = {"first","second","third"}; // @7
        vector<string> log; // @8
        array<binary_semaphore,3> gates = {binary_semaphore(0),binary_semaphore(0),binary_semaphore(0)}; // @9
        gates[0].release(); // @11
        vector<thread> jobs; // @12
        for (int i = 0; i < n; ++i) { // @13
            int role = order[i] - 1; // @14
            jobs.emplace_back([&, role]() { // @15
                gates[role].acquire(); // @16
                log.push_back(words[role]); // @17
                if (role + 1 < n) { // @18
                    gates[role + 1].release(); // @19
                }
            }); // @21
        }
        for (auto& job : jobs) { // @23
            job.join(); // @24
        }
        string out; // @26
        for (int i = 0; i < n; ++i) { // @27
            out += log[i]; // @28
        }
        return out; // @30
    }
};
%%
auto a=in.ints(); auto b=a; sort(b.begin(),b.end());
in.check(b==vector<int>{1,2,3},"需要线程排列。");
return s.printInOrder(a);
