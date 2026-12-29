class Solution {
public:
    string fizzBuzz(int n) { // @5
        int size = n; // @6
        vector<int> owner(size); // @7
        for (int i = 0; i < size; ++i) { // @8
            int x = i + 1; // @9
            owner[i] = (x % 3 == 0 ? 1 : 0) + (x % 5 == 0 ? 2 : 0); // @10
        }
        vector<string> log; // @12
        mutex lock; // @13
        condition_variable ready; // @14
        int turn = 0; // @15
        vector<thread> jobs; // @16
        for (int r = 0; r < 4; ++r) { // @17
            int role = r; // @18
            jobs.emplace_back([&, role]() { // @19
                for (int i = 0; i < size; ++i) { // @20
                    if (owner[i] != role) { // @21
                        continue; // @22
                    }
                    unique_lock<mutex> guard(lock); // @24
                    while (turn != i) { // @25
                        ready.wait(guard); // @26
                    }
                    string token = role == 0 ? to_string(i + 1) : role == 1 ? "fizz" : role == 2 ? "buzz" : "fizzbuzz"; // @28
                    log.push_back(token); // @29
                    ++turn; // @30
                    ready.notify_all(); // @31
                    guard.unlock(); // @32
                }
            }); // @34
        }
        for (auto& job : jobs) { // @36
            job.join(); // @37
        }
        string out; // @39
        for (int i = 0; i < size; ++i) { // @40
            if (i > 0) { // @41
                out += ' '; // @42
            }
            out += log[i]; // @44
        }
        return out; // @46
    }
};
%%
return s.fizzBuzz(in.range(in.num(), 1, 32));
