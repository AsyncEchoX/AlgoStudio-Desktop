class Solution {
public:
    int findKthLargest(vector<int>& a, int k) { // @5
        int at = int(a.size()) - k; // @6
        return select(a, 0, int(a.size()), at); // @7
    }
    int select(vector<int>& a, int lo, int hi, int at) { // @9
        if (hi - lo <= 5) { // @10
            sort(a.begin()+lo, a.begin()+hi); // @11
            return a[at]; // @12
        }
        int m = 0; // @14
        for (int p = lo; p < hi; p += 5) { // @15
            int end = min(p + 5, hi); // @16
            sort(a.begin()+p, a.begin()+end); // @17
            int mid = p + (end - p) / 2; // @18
            swap(a, lo + m, mid); // @19
            m++; // @20
        }
        int pivot = select(a, lo, lo + m, lo + m / 2); // @22
        int lt = lo, i = lo, gt = hi; // @23
        while (i < gt) { // @24
            if (a[i] < pivot) { // @25
                swap(a, lt, i); // @26
                lt++; // @27
                i++; // @28
            } else if (a[i] > pivot) { // @29
                gt--; // @30
                swap(a, i, gt); // @31
            } else { // @32
                i++; // @33
            }
        }
        if (at < lt) { // @36
            int answer = select(a, lo, lt, at); // @37
            return answer; // @38
        }
        if (at >= gt) { // @40
            int answer = select(a, gt, hi, at); // @41
            return answer; // @42
        }
        return pivot; // @44
    }
    void swap(vector<int>& a, int x, int y) { // @46
        int v = a[x]; // @47
        a[x] = a[y]; // @48
        a[y] = v; // @49
    }
};
%%
auto a = in.ints();
in.check(!a.empty(), "数组必须非空");
int k = in.range(in.num(), 1, int(a.size()));
return s.findKthLargest(a, k);
