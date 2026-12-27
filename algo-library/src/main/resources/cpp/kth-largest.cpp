class Solution {
public:
    void swap(vector<int>& a, int i, int j) { // @5
        int temp = a[i]; // @6
        a[i] = a[j]; // @7
        a[j] = temp; // @8
    }

    int findKthLargest(vector<int>& nums, int k) { // @11
        int target = int(nums.size()) - k; // @12
        int lo = 0, hi = int(nums.size()); // @13
        PivotRandom random(215); // @14 固定种子，让两种语言逐轮选择相同的基准
        while (true) { // @15
            int pivot = nums[lo + random.nextInt(hi - lo)]; // @16
            int lt = lo, i = lo, gt = hi; // @17
            while (i < gt) { // @18
                if (nums[i] < pivot) { // @19
                    if (i != lt) { // @20
                        swap(nums, i, lt); // @21
                    }
                    ++lt; // @23
                    ++i; // @24
                } else if (nums[i] > pivot) { // @25
                    --gt; // @26
                    if (i != gt) { // @27
                        swap(nums, i, gt); // @28
                    }
                } else { // @30
                    ++i; // @31
                }
            }
            if (target < lt) { // @34
                hi = lt; // @35
            } else if (target >= gt) { // @36
                lo = gt; // @37
            } else { // @38
                return pivot; // @39
            }
        }
    }
private:
    struct PivotRandom { // 为可重复的课堂动画统一两种语言的随机下标序列
        static constexpr uint64_t mask = (1ULL << 48) - 1; // 迭代状态保留低 48 位
        static constexpr uint64_t factor = 0x5DEECE66DULL; // 与课程随机序列一致的递推系数
        uint64_t state; // 当前状态
        explicit PivotRandom(uint64_t seed) : state((seed ^ factor) & mask) {} // 用固定种子初始化
        uint64_t next31() { // 每次返回更新后状态的高 31 位
            state = (state * factor + 11) & mask; // 用无符号运算保留所需位数
            return state >> 17; // 得到非负整数
        }
        int nextInt(int bound) { // 返回左闭右开区间 [0, bound) 内的偏移
            if ((bound & (bound - 1)) == 0) return int((bound * next31()) >> 31); // 2 的幂可直接取高位
            while (true) { // 丢弃无法平均分组的尾段
                uint64_t bits = next31(), value = bits % bound; // 先按区间长度取余
                if (bits - value + bound <= (1ULL << 31)) return int(value); // 仅保留完整组
            }
        }
    };
};
%%
auto a = in.ints();
in.check(!a.empty(), "数组必须非空");
int k = in.range(in.num(), 1, int(a.size()));
return s.findKthLargest(a, k);
