class Solution {
public:
    vector<int> intersection(vector<int>& a, vector<int>& b) { // @5
        vector<int> result = intersectionRec(a, b); // @6
        return result; // @7
    }

    vector<int> intersectionRec(vector<int>& a, vector<int>& b) { // @10
        if (int(a.size()) > int(b.size())) { // @11
            vector<int> result = intersectionRec(b, a); // @12
            return result; // @13
        }
        unordered_set<int> available = unordered_set<int>(); // @15
        for (int x : a) { // @16
            available.insert(x); // @17
        }
        vector<int> ans = vector<int>(); // @19
        for (int y : b) { // @20
            if (available.contains(y)) { // @21
                ans.push_back(y); // @22
                available.erase(y); // @23
            }
        }
        return ans; // @26
    }
};
%%
auto a = in.ints();
auto b = in.ints();
in.check(0 <= int(a.size()) && int(a.size()) <= 64, "a 长度应在 0 到 64 之间。"s);
for (int item : a) {
    in.check(-1000000 <= item && item <= 1000000, "a 每个值应在 -1000000 至 1000000 之间。"s);
}
in.check(0 <= int(b.size()) && int(b.size()) <= 64, "b 长度应在 0 到 64 之间。"s);
for (int item : b) {
    in.check(-1000000 <= item && item <= 1000000, "b 每个值应在 -1000000 至 1000000 之间。"s);
}
auto matches=s.intersection(a, b);
sort(matches.begin(),matches.end());
return matches;
