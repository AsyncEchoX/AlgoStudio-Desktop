class Solution {
public:
    string findSecretWord(vector<string>& words, int limit, function<int(string)> guess) { // @5
        int n = int(words.size()); // @6
        vector<int> live(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            live[i] = 1; // @9
        }
        vector<vector<int>> same(n, vector<int>(n)); // @11
        for (int i = 0; i < n; ++i) { // @12
            for (int j = 0; j < n; ++j) { // @13
                for (int k = 0; k < 6; ++k) { // @14
                    if (words[i][k] == words[j][k]) { // @15
                        same[i][j] += 1; // @16
                    }
                }
            }
        }
        for (int turn = 0; turn < limit; ++turn) { // @21
            int best = -1; // @22
            int bound = n + 1; // @23
            for (int i = 0; i < n; ++i) { // @24
                if (live[i] == 1) { // @25
                    int score = 0; // @26
                    vector<int> bucket(7); // @27
                    for (int j = 0; j < n; ++j) { // @28
                        if (live[j] == 1) { // @29
                            int hits = same[i][j]; // @30
                            bucket[hits] += 1; // @31
                            score = max(score, bucket[hits]); // @32
                        }
                    }
                    if (score < bound) { // @35
                        best = i; // @36
                        bound = score; // @37
                    }
                }
            }
            int reply = guess(words[best]); // @41
            if (reply == 6) { // @42
                return words[best]; // @43
            }
            for (int j = 0; j < n; ++j) { // @45
                if (live[j] == 1) { // @46
                    int matches = same[best][j]; // @47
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
