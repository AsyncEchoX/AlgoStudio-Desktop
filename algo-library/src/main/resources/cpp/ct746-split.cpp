class Solution {
public:
    vector<string> ipToCIDR(long long start, int n) { // @5
        vector<string> out; // @6
        long long end = start + n; // @7
        vector<array<long long,3>> stack; // @8
        stack.push_back({0,4294967296LL,0}); // @9
        while (!stack.empty()) { // @10
            auto item = stack.back(); stack.pop_back(); // @11
            long long base = item[0]; // @12
            long long size = item[1]; // @13
            long long prefix = item[2]; // @14
            if (base < end && base + size > start) { // @15
                if (start <= base && base + size <= end) { // @16
                    string text; // @17
                    for (int shift = 24; shift >= 0; shift -= 8) { // @18
                        if (shift < 24) { // @19
                            text += "."; // @20
                        }
                        text += to_string((base >> shift) & 255); // @22
                    }
                    out.push_back(text + "/" + to_string(prefix)); // @24
                }
                else { // @26
                    long long half = size / 2; // @27
                    stack.push_back({base+half,half,prefix+1}); // @28
                    stack.push_back({base,half,prefix+1}); // @29
                }
            }
        }
        return out; // @33
    }
};
%%
auto ip=in.line(); int n=in.range(in.num(),1,1000);
in.check(regex_match(ip,regex("(0|[1-9][0-9]{0,2})([.](0|[1-9][0-9]{0,2})){3}")),"地址格式无效。");
long long a=0; istringstream src(ip); string t; while(getline(src,t,'.')) a=a*256+in.range(stoi(t),0,255);
in.check(a+n<=4294967296LL,"地址越界。");
return s.ipToCIDR(a,n);
