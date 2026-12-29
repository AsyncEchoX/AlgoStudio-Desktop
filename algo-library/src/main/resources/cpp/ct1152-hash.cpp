class Solution {
public:
    int numUniqueEmails(const vector<string>& emails) { // @5
        unordered_set<string> seen; // @6
        for (const auto& mail:emails) { // @7
            int at=mail.find('@'); // @8
            string local; // @9
            for (int i=0;i<at;i++) { // @10
                char ch=mail[i]; // @11
                if (ch=='+') { // @12
                    break; // @13
                }
                if (ch!='.') { // @15
                    local.push_back(ch); // @16
                }
            }
            string key=local+mail.substr(at); // @19
            seen.insert(key); // @20
        }
        return seen.size(); // @22
    }
};
%%
auto emails=in.words();
in.check(!emails.empty() && emails.size()<=40,"请输入一至四十项。");
regex form("[a-z][a-z.+]*@[a-z]+([.][a-z]+)*[.]com");
for(auto& item:emails) in.check(item.size()<=100 && regex_match(item,form),"请按邮件格式输入小写地址，域名以 .com 结尾。");
return s.numUniqueEmails(emails);
