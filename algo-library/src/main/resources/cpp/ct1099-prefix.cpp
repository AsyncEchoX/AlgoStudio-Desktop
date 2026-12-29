class Solution {
public:
    string replaceWords(vector<string>& roots,const string& sentence) { // @5
        vector<string> words; // @6
        istringstream stream(sentence); // 使用内存字符串流读取每个词。
        for (string token;stream>>token;) words.push_back(token); // 将单词按出现顺序保存。
        unordered_set<string> dict(roots.begin(),roots.end()); // @7
        for (int i=0;i<int(words.size());i++) { // @8
            const string& word=words[i]; // @9
            for (int size=1;size<=int(word.size());size++) { // @10
                string part=word.substr(0,size); // @11
                if (dict.count(part)) { // @12
                    words[i]=part; // @13
                    break; // @14
                }
            }
        }
        string answer; // 准备以单空格拼接。
        for (auto& item:words) { if (!answer.empty()) answer+=' '; answer+=item; } // 按原顺序拼接替换后的单词。
        return answer; // @18
    }
};
%%
auto roots=in.words();
string sentence=in.line();
in.check(roots.size()<=24 && sentence.size()<=80 && regex_match(sentence,regex("[a-z]+( [a-z]+)*")),"检查词数、句长和单词间空格。");
for(const auto& r:roots) in.check(regex_match(r,regex("[a-z]{1,20}")),"词根由一至二十个小写字母组成。");
return s.replaceWords(roots,sentence);
