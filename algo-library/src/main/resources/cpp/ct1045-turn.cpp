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
        int turn=0; // @17
        ZigzagIterator(const vector<int>& a,const vector<int>& b) { // @18
            rows={&a,&b}; // @19
        }
        bool hasNext() { // @21
            return pos[0]<int(rows[0]->size()) || pos[1]<int(rows[1]->size()); // @22
        }
        int next() { // @24
            int r=turn; // @25
            if (pos[r]==int(rows[r]->size())) { // @26
                r=1-r; // @27
            }
            int value=(*rows[r])[pos[r]]; // @29
            pos[r]++; // @30
            turn=1-r; // @31
            return value; // @32
        }
    };
};
%%
auto a=in.ints(); auto b=in.ints(); in.check(a.size()+b.size()<=60,"两行总长度至多 60。"); return s.simulate(a,b);
