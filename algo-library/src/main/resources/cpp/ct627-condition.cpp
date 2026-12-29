class Solution {
public:
    string printInOrder(vector<int>& order) { // @5
        int n = int(order.size()); // @6
        vector<string> words = {"first","second","third"}; // @7
        vector<string> log; // @8
        mutex lock; // @9
        condition_variable ready; // @10
        int turn = 0; // @11
        vector<thread> jobs; // @12
        for (int i = 0; i < n; ++i) { // @13
            int role = order[i] - 1; // @14
            jobs.emplace_back([&, role]() { // @15
                unique_lock<mutex> guard(lock); // @16
                while (turn != role) { // @17
                    ready.wait(guard); // @18
                }
                log.push_back(words[role]); // @20
                turn += 1; // @21
                ready.notify_all(); // @22
                guard.unlock(); // @23
            }); // @24
        }
        for (auto& job : jobs) { // @26
            job.join(); // @27
        }
        string out; // @29
        for (int i = 0; i < n; ++i) { // @30
            out += log[i]; // @31
        }
        return out; // @33
    }
};
%%
auto a=in.ints(); auto b=a; sort(b.begin(),b.end());
in.check(b==vector<int>{1,2,3},"需要线程排列。");
return s.printInOrder(a);
