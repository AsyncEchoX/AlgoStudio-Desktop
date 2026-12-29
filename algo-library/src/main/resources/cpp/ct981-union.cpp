class Solution {
public:
    int numSimilarGroups(vector<string>& words) { // @5
        int n = int(words.size()); // @6
        int width = int(words[0].size()); // @7
        vector<int> parent(n); // @8
        int groups = n; // @9
        for (int i = 0; i < n; ++i) { // @10
            parent[i] = i; // @11
        }
        for (int i = 0; i < n; ++i) { // @13
            for (int j = i + 1; j < n; ++j) { // @14
                int diff = 0; // @15
                for (int k = 0; k < width; ++k) { // @16
                    if (words[i][k] != words[j][k]) { // @17
                        diff += 1; // @18
                    }
                }
                if (diff == 0 || diff == 2) { // @21
                    int a = i; // @22
                    while (parent[a] != a) { // @23
                        a = parent[a]; // @24
                    }
                    int b = j; // @26
                    while (parent[b] != b) { // @27
                        b = parent[b]; // @28
                    }
                    if (a != b) { // @30
                        parent[a] = b; // @31
                        groups -= 1; // @32
                    }
                }
            }
        }
        return groups; // @37
    }
};
%%
auto w=in.words();
in.check(int(w.size()) >= 1 && int(w.size()) <= 14,"单词数无效。");
string base=w[0];sort(base.begin(),base.end());
for(auto x:w){sort(x.begin(),x.end());in.check(regex_match(x,regex("[a-z]{1,9}"))&&x==base,"单词必须互为异位词。");}
return s.numSimilarGroups(w);
