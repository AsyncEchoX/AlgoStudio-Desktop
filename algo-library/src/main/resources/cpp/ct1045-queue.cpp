class Solution {
public:
    vector<int> simulate(const vector<int>& a,const vector<int>& b) { // @5
        ZigzagIterator it(a,b); // @6
        vector<int> out; // @7
        while (it.hasNext()) { // @8
            int value=it.next(); // @9
            out.push_back(value); // @10
        }
        return out; // @12
    }
    struct ZigzagIterator { // @14
        array<const vector<int>*,2> rows; // @15
        array<int,2> pos{}; // @16
        deque<int> q; // @17
        ZigzagIterator(const vector<int>& a,const vector<int>& b) { // @18
            rows={&a,&b}; // @19
            for (int r=0;r<2;r++) { // @20
                if (!rows[r]->empty()) { // @21
                    q.push_back(r); // @22
                }
            }
        }
        bool hasNext() { // @26
            return !q.empty(); // @27
        }
        int next() { // @29
            int r=q.front(); // @30
            q.pop_front(); // 移除已取行号。
            int value=(*rows[r])[pos[r]]; // @31
            pos[r]++; // @32
            if (pos[r]<int(rows[r]->size())) { // @33
                q.push_back(r); // @34
            }
            return value; // @36
        }
    };
};
%%
auto a=in.ints(); auto b=in.ints(); in.check(a.size()+b.size()<=60,"两行总长度至多 60。"); return s.simulate(a,b);
