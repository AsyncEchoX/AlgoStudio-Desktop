class Solution {
public:
    struct ListNode { // 节点保存一个值和一个指向后继的指针
        int val; // 节点的值
        ListNode* next = nullptr; // 尾节点没有后继，next 默认指向空地址 nullptr
        explicit ListNode(int x) : val(x) {} // 通过成员初始化列表设置 val，next 沿用默认初值 nullptr
    };
    ListNode* mergeKLists(vector<ListNode*>& lists) { // @5
        int k = int(lists.size()); // @6
        for (int width = 1; width < k; width *= 2) { // @7
            for (int i = 0; i + width < k; i += 2 * width) { // @8
                lists[i] = merge(lists[i], lists[i+width]); // @9
            }
        }
        return k == 0 ? nullptr : lists[0]; // @12
    }
    ListNode* merge(ListNode* a, ListNode* b) { // @14
        ListNode anchor(0); ListNode* dummy = &anchor; // @15
        ListNode* tail = dummy; // @16
        while (a != nullptr && b != nullptr) { // @17
            if (a->val <= b->val) { // @18
                tail->next = a; // @19
                a = a->next; // @20
            } else { // @21
                tail->next = b; // @22
                b = b->next; // @23
            }
            tail = tail->next; // @25
        }
        tail->next = a == nullptr ? b : a; // @27
        return dummy->next; // @28
    }

    deque<ListNode> nodes; // 节点由双端队列拥有，尾部追加不会使已有节点的地址失效
    ListNode* list(const vector<int>& values) { // 将一行输入连成单链表
        ListNode* head = nullptr; // 初始链表为空
        for (int i = int(values.size()) - 1; i >= 0; --i) { // 倒序头插保持原序
            ListNode* node = &nodes.emplace_back(values[i]); // 在稳定的存储位置创建节点
            node->next = head; // 让新节点接住已有的链
            head = node; // 令 head 指向新建节点，下一次在它前面插入
        }
        return head; // 返回新链的首节点指针，输入为空时返回 nullptr
    }
    vector<int> values(ListNode* head) { // 沿当前链依次读取节点
        vector<int> ans; // 顺序收集节点值
        for (; head; head = head->next) ans.push_back(head->val); // head 非空时收集节点值并前进，遇到 nullptr 即停止
        return ans; // 按链表顺序输出
    }
};
%%
int k = in.range(in.num(), 0, 10);
int count = 0;
vector<Solution::ListNode*> heads;
for (int i = 0; i < k; ++i) {
    auto a = in.ints();
    count += int(a.size());
    in.check(count <= 40, "合计最多 40 项");
    in.check(is_sorted(a.begin(), a.end()), "每条输入链都要有序");
    heads.push_back(s.list(a));
}
return s.values(s.mergeKLists(heads));
