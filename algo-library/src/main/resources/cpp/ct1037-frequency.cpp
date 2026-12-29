class Solution {
public:
    string findSecretWord(vector<string>& words, int limit, function<int(string)> guess) { // @5
        int n = int(words.size()); // @6
        vector<int> live(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            live[i] = 1; // @9
        }
        for (int turn = 0; turn < limit; ++turn) { // @11
            vector<vector<int>> freq(6, vector<int>(26)); // @12
            for (int j = 0; j < n; ++j) { // @13
                if (live[j] == 1) { // @14
                    for (int k = 0; k < 6; ++k) { // @15
                        int c = words[j][k] - 'a'; // @16
                        freq[k][c] += 1; // @17
                    }
                }
            }
            int best = -1; // @21
            int bound = -1; // @22
            for (int i = 0; i < n; ++i) { // @23
                if (live[i] == 1) { // @24
                    int score = 0; // @25
                    for (int k = 0; k < 6; ++k) { // @26
                        int c = words[i][k] - 'a'; // @27
                        score += freq[k][c]; // @28
                    }
                    if (score > bound) { // @30
                        best = i; // @31
                        bound = score; // @32
                    }
                }
            }
            int reply = guess(words[best]); // @36
            if (reply == 6) { // @37
                return words[best]; // @38
            }
            for (int j = 0; j < n; ++j) { // @40
                if (live[j] == 1) { // @41
                    int matches = 0; // @42
                    for (int k = 0; k < 6; ++k) { // @43
                        if (words[best][k] == words[j][k]) { // @44
                            matches += 1; // @45
                        }
                    }
                    if (matches != reply) { // @48
                        live[j] = 0; // @49
                    }
                }
            }
        }
        return string(); // @54
    }
};
%%
auto words=in.words();auto secret=in.line();int limit=in.range(in.num(),10,30),calls=0;
set<string> valid(words.begin(),words.end());in.check(words.size()<=10&&valid.size()==words.size()&&valid.count(secret),"词表或秘密词无效。");

for(auto& w:words)in.check(regex_match(w,regex("[a-z]{6}")),"需要六位小写单词。");
return s.findSecretWord(words,limit,[&](string w){in.check(valid.count(w)&&++calls<=limit,"猜测无效或超限。");int hits=0;for(int k=0;k<6;k++)if(w[k]==secret[k])hits++;return hits;});
