class Solution {
public:
    struct ListNode { // @5
        int val; // @6
        ListNode* next = nullptr; // @7
        explicit ListNode(int val) : val(val) {} // @8
    };
    deque<ListNode> pool; // 由解法对象管理节点的生命周期，向末尾添加不会使已有指针失效。
    ListNode* makeListNode(int val) { // 在节点池中构造节点。
        pool.emplace_back(val); // 就地保存新节点。
        return &pool.back(); // 返回新节点的稳定地址。
    }
    int getRandom(ListNode* head, vector<int>& draws) { // @10
        vector<int> values = vector<int>(); // @11
        ListNode* cur = head; // @12
        while (cur != nullptr) { // @13
            values.push_back(cur->val); // @14
            cur = cur->next; // @15
        }
        int index = int(draws.size()) - 1; // @17
        while (draws[index] != 0) { // @18
            index -= 1; // @19
        }
        return values[index]; // @21
    }
};
%%
auto headValues = in.ints();
in.check(headValues.size() <= 100, "链表最多 100 项。");
Solution::ListNode* head = nullptr;
for (int headIndex = int(headValues.size()) - 1; headIndex >= 0; --headIndex) {
    auto headChild = s.makeListNode(headValues[headIndex]);
    headChild->next = head;
    head = headChild;
}
auto draws = in.ints();
in.check(1 <= int(draws.size()) && int(draws.size()) <= 48, "抽签次数应在 1 至 48 之间。"s);
Solution::ListNode* scanIn = head;
for (int pIn = 0; pIn < int(draws.size()); ++pIn) {
    in.check(scanIn != nullptr && (0 <= draws[pIn] && draws[pIn] <= pIn), "第 i 个签号从 0 到 i−1，且签数应与链表长度一致。"s);
    scanIn = scanIn->next;
}
in.check(scanIn == nullptr, "请给每个节点一个签号。"s);
return s.getRandom(head, draws);
