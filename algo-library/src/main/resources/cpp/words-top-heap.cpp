class Solution {
public:
    vector<string> topKFrequent(vector<string>& words, int k) { // @5
        unordered_map<string, int> freq = unordered_map<string, int>(); // @6
        vector<string> uniqueWords = vector<string>(); // @7
        for (const auto& word : words) { // @8
            if (!freq.contains(word)) { // @9
                uniqueWords.push_back(word); // @10
                freq[word] = 0; // @11
            }
            freq[word] += 1; // @13
        }
        vector<string> heap = vector<string>(); // @15
        vector<string> ans = vector<string>(); // @16
        if (k == 0) { // @17
            return ans; // @18
        }
        for (const auto& word : uniqueWords) { // @20
            if (int(heap.size()) < k) { // @21
                heap.push_back(word); // @22
                int i = int(heap.size()) - 1; // @23
                while (i > 0) { // @24
                    int parent = (i - 1) / 2; // @25
                    bool rise = worse(heap[i], heap[parent], freq); // @26
                    if (!rise) { // @27
                        break; // @28
                    }
                    string tmp = heap[i]; // @30
                    heap[i] = heap[parent]; // @31
                    heap[parent] = tmp; // @32
                    i = parent; // @33
                }
            } else { // @35
                bool replace = worse(heap[0], word, freq); // @36
                if (replace) { // @37
                    heap[0] = word; // @38
                    sink(heap, freq); // @39
                }
            }
        }
        while (int(heap.size()) > 0) { // @43
            ans.push_back(heap[0]); // @44
            heap[0] = heap.back(); // @45
            heap.pop_back(); // @46
            sink(heap, freq); // @47
        }
        reverse(ans.begin(), ans.end()); // @49
        return ans; // @50
    }

    bool worse(const string& a, const string& b, unordered_map<string, int>& freq) { // @53
        if (freq[a] == freq[b]) { // @54
            return a > b; // @55
        }
        return freq[a] < freq[b]; // @57
    }

    void sink(vector<string>& heap, unordered_map<string, int>& freq) { // @60
        int i = 0; // @61
        while (2 * i + 1 < int(heap.size())) { // @62
            int child = 2 * i + 1; // @63
            if (child + 1 < int(heap.size())) { // @64
                bool useRight = worse(heap[child + 1], heap[child], freq); // @65
                if (useRight) { // @66
                    child += 1; // @67
                }
            }
            bool moveUp = worse(heap[child], heap[i], freq); // @70
            if (!moveUp) { // @71
                break; // @72
            }
            string tmp = heap[i]; // @74
            heap[i] = heap[child]; // @75
            heap[child] = tmp; // @76
            i = child; // @77
        }
        return; // @79
    }
};
%%
auto words = in.words();
auto k = in.num();
in.check(int(words.size()) <= 45, "最多输入 45 个单词。"s);
unordered_set<string> unique = unordered_set<string>();
for (const auto& wordIn : words) {
    in.check(1 <= int(wordIn.size()) && int(wordIn.size()) <= 16, "单词最长为 16 个字母。"s);
    for (char chIn : wordIn) {
        in.check('a' <= chIn && chIn <= 'z', "仅输入小写英文字母。"s);
    }
    unique.insert(wordIn);
}
in.check(0 <= k && k <= int(unique.size()), "k 应在 0 到不同单词数量之间。"s);
return s.topKFrequent(words, k);
