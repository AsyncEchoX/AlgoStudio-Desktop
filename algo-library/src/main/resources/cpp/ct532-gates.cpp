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
        array<binary_semaphore, 4> gates = {binary_semaphore(0), binary_semaphore(0), binary_semaphore(0), binary_semaphore(0)}; // @13,14
        gates[owner[0]].release(); // @15
        vector<thread> jobs; // @16
        for (int r = 0; r < 4; ++r) { // @17
            int role = r; // @18
            jobs.emplace_back([&, role]() { // @19
                for (int i = 0; i < size; ++i) { // @20
                    if (owner[i] != role) { // @21
                        continue; // @22
                    }
                    gates[role].acquire(); // @24
                    string token = role == 0 ? to_string(i + 1) : role == 1 ? "fizz" : role == 2 ? "buzz" : "fizzbuzz"; // @25
                    log.push_back(token); // @26
                    if (i + 1 < size) { // @27
                        gates[owner[i + 1]].release(); // @28
                    }
                }
            }); // @31
        }
        for (auto& job : jobs) { // @33
            job.join(); // @34
        }
        string out; // @36
        for (int i = 0; i < size; ++i) { // @37
            if (i > 0) { // @38
                out += ' '; // @39
            }
            out += log[i]; // @41
        }
        return out; // @43
    }
};
%%
return s.fizzBuzz(in.range(in.num(), 1, 32));
