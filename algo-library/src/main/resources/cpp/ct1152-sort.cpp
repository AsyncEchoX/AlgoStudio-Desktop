class Solution {
public:
    int numUniqueEmails(const vector<string>& emails) { // @5
        vector<string> keys; // @6
        for (const auto& mail:emails) { // @7
            int at=mail.find('@'); // @8
            int plus=mail.find('+')==string::npos?-1:int(mail.find('+')); // @9
            int stop=plus<0?at:plus; // @10
            string local=mail.substr(0,stop); // @11
            erase(local,'.'); // 仅在本地名副本上移除句点。
            keys.push_back(local+mail.substr(at)); // @12
        }
        sort(keys.begin(),keys.end()); // @14
        int count=0; // @15
        for (int i=0;i<int(keys.size());i++) { // @16
            if (i==0 || keys[i]!=keys[i-1]) { // @17
                count++; // @18
            }
        }
        return count; // @21
    }
};
%%
auto emails=in.words();
in.check(!emails.empty() && emails.size()<=40,"请输入一至四十项。");
regex form("[a-z][a-z.+]*@[a-z]+([.][a-z]+)*[.]com");
for(auto& item:emails) in.check(item.size()<=100 && regex_match(item,form),"请按邮件格式输入小写地址，域名以 .com 结尾。");
return s.numUniqueEmails(emails);
