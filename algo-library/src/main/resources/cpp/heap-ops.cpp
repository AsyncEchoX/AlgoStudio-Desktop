class Solution {
public:
    vector<int> drainHeap(const vector<int>& nums, bool min) { // @5 两行输入保留旧接口
        return editHeap(nums, min, {}); // @6
    }

    vector<int> editHeap(const vector<int>& nums, bool min, const vector<vector<string>>& ops) { // @9
        vector<int> heap; // @10
        vector<int> out; // @11
        for (int i = 0; i < int(nums.size()); ++i) { // @12
            push(heap, nums[i], min); // @13
        }
        if (ops.empty()) { // @15
            while (!heap.empty()) { // @16
                pop(heap, min, out); // @17
            }
        }
        for (int i = 0; i < int(ops.size()); ++i) { // @20
            const auto& op = ops[i]; // @21
            const string& cmd = op[0]; // @22
            if (op.size() != (cmd == "push" ? 2U : 1U)) throw invalid_argument("请检查堆操作的参数个数"); // @23
            if (cmd == "build") { // @24
                continue; // @25
            } else if (cmd == "push") { // @26
                if (heap.size() >= 128) throw invalid_argument("堆内最多保留 128 项"); // @27
                size_t end = 0; // 解析后确认没有残留非数字字符
                int value = stoi(op[1], &end); // @28
                if (end != op[1].size()) throw invalid_argument("push 需要整数"); // 必须读取完整参数
                push(heap, value, min); // @29
            } else if (cmd == "drain") { // @30
                while (!heap.empty()) { // @31
                    pop(heap, min, out); // @32
                }
            } else if (cmd == "top" || cmd == "pop") { // @34
                if (heap.empty()) throw invalid_argument("空堆不能执行 " + cmd); // @35
                if (cmd == "top") { // @36
                    out.push_back(heap.front()); // @37
                } else { // @38
                    pop(heap, min, out); // @39
                }
            } else { // @41
                throw invalid_argument("可用操作为 build、push、pop、top 或 drain"); // @42
            }
        }
        return out; // @45 依次返回查看和删除时记录的堆顶
    }

private:
    bool better(int x, int y, bool min) { // @48
        return min ? x < y : x > y; // @49
    }

    void push(vector<int>& heap, int value, bool min) { // @52
        heap.push_back(value); // @53 追加新叶子，保持完全二叉树形状。vector 尾端追加均摊为常数时间
        int child = int(heap.size()) - 1; // @54
        while (child > 0) { // @55
            int parent = (child - 1) / 2; // @56
            if (!better(heap[child], heap[parent], min)) break; // @57
            swap(heap[parent], heap[child]); // @58
            child = parent; // @59
        }
        return; // @61
    }

    void pop(vector<int>& heap, bool min, vector<int>& out) { // @64
        int root = heap.front(); // @65
        out.push_back(root); // @66
        int last = heap.back(); heap.pop_back(); // @67 先保存末尾的值，再删除最后一个叶子
        if (heap.empty()) { // @68
            return; // @69
        }
        heap[0] = last; // @71
        int parent = 0; // @72
        while (2 * parent + 1 < int(heap.size())) { // @73
            int child = 2 * parent + 1; // @74
            if (child + 1 < int(heap.size()) && better(heap[child+1], heap[child], min)) { // @75
                ++child; // @76
            }
            if (!better(heap[child], heap[parent], min)) break; // @78
            swap(heap[parent], heap[child]); // @79
            parent = child; // @80
        }
        return; // @82
    }
};
%%
auto a = in.ints();
auto mode = in.line();
auto first = mode.find_first_not_of(" \t");
if (first != string::npos) mode = mode.substr(first, mode.find_last_not_of(" \t") - first + 1);
in.check(mode == "min" || mode == "max", "第二行应填写 min 或 max");
auto ops = in.operations();
if (ops.empty()) return s.drainHeap(a, mode == "min");
return s.editHeap(a, mode == "min", ops);
