struct ListNode { // @24 节点地址用来区分重复值
    int val; // @25
    ListNode* next = nullptr; // @26 后继指针默认为空
    explicit ListNode(int x) : val(x) {} // @27 用构造函数初始化节点值
};

class Solution {
    deque<ListNode> nodes; // 在尾部构造节点，已有地址保持有效，退出时统一释放内存
public:
    ListNode* mergeKLists(const vector<ListNode*>& lists) { // @5 每条链只放入首个未取节点
        auto greaterValue = [](ListNode* a, ListNode* b) { return a->val > b->val; }; // 将较大的值排在较低优先级
        priority_queue<ListNode*, vector<ListNode*>, decltype(greaterValue)> pq(greaterValue); // @6 比较节点值的小根堆
        ListNode dummy(0), *tail = &dummy; // @7 用局部哨兵统一第一项的接入
        for (ListNode* head : lists) { // @8
            if (head) { // @9
                pq.push(head); // @10
            }
        }
        while (!pq.empty()) { // @13
            ListNode* p = pq.top(); // 先读出最小候选
            pq.pop(); // @14 移除堆顶，旧节点地址仍由输入容器持有
            tail->next = p; // @15
            tail = p; // @16
            if (p->next) { // @17
                pq.push(p->next); // @18
            }
        }
        return dummy.next; // @21
    }

    ListNode* list(const vector<int>& a) { // @30 从输入尾部向前构造链表
        ListNode* head = nullptr; // @31 空数组对应空链表
        for (int i = int(a.size()) - 1; i >= 0; --i) { // @32 逆序头插保持输入顺序
            ListNode* p = &nodes.emplace_back(a[i]); // @33 在双端队列中直接构造并取得稳定地址
            p->next = head; // @34
            head = p; // @35 将头指针 head 更新为刚接入的节点地址 p
        }
        return head; // @37
    }

    vector<int> values(ListNode* head) { // @40 只在无环结果上沿 next 读值
        vector<int> out; // @41
        for (ListNode* p = head; p; p = p->next) out.push_back(p->val); // @42
        return out; // @43
    }
};
%%
int k = in.range(in.num(), 0, 10);
int count = 0;
vector<ListNode*> heads;
for (int i = 0; i < k; ++i) {
    auto a = in.ints();
    count += int(a.size());
    in.check(count <= 40, "合计最多 40 项");
    in.check(is_sorted(a.begin(), a.end()), "每条输入链都要有序");
    heads.push_back(s.list(a));
}
return s.values(s.mergeKLists(heads));
