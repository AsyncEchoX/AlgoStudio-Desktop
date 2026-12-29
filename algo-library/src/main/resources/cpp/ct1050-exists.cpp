class Solution {
public:
    vector<string> deleteDuplicateEmails(vector<int>& ids, vector<string>& mail) { // @5
        int n = int(ids.size()); // @6
        vector<int> order(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            order[i] = i; // @9
        }
        stable_sort(order.begin(), order.end(), [&](int i, int j) { return ids[i] < ids[j]; }); // @11
        vector<string> out; // @12
        for (int i : order) { // @13
            bool drop = false; // @14
            for (int j = 0; j < n; ++j) { // @15
                if (ids[j] < ids[i] && mail[j] == mail[i]) { // @16
                    drop = true; // @17
                    break; // @18
                }
            }
            if (!drop) { // @21
                string row = to_string(ids[i]) + " " + mail[i]; // @22
                out.push_back(row); // @23
            }
        }
        return out; // @26
    }
};
%%
auto ids=in.ints();auto mail=in.words();
in.check(int(ids.size()) <= 32 && int(ids.size()) == int(mail.size()),"两列长度不一致或过长。");
set<int> seen;for(int id:ids)in.check(id>0&&seen.insert(id).second,"编号需要为互异正整数。");
for(auto& t:mail)in.check(t.size()<=64&&regex_match(t,regex("[a-z0-9._%+'-]+@[a-z0-9-]+([.][a-z0-9-]+)+")),"邮箱格式无效。");
return s.deleteDuplicateEmails(ids,mail);
