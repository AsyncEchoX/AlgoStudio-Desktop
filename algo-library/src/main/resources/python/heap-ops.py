class Solution:  # @4 把解法和辅助方法放在同一类中。
    def drainHeap(self, nums: list[int], minimum: bool) -> list[int]:  # @5
        return self.editHeap(nums, minimum, [])  # @6

    def editHeap(self, nums: list[int], minimum: bool, ops: list[list[str]]) -> list[int]:  # @9
        heap = []  # @10
        out = []  # @11
        for i in range(len(nums)):  # @12
            self.push(heap, nums[i], minimum)  # @13
        if len(ops) == 0:  # @15
            while heap:  # @16
                self.pop(heap, minimum, out)  # @17
        for i in range(len(ops)):  # @20
            op = ops[i]  # @21
            cmd = op[0]  # @22
            if len(op) != (2 if cmd == 'push' else 1):  # @23
                raise ValueError('请检查堆操作的参数个数')  # @- 输入校验未通过，请检查堆操作的参数个数。
            if cmd == 'build':  # @24
                continue  # @25
            elif cmd == 'push':  # @26
                if len(heap) >= 128:  # @27
                    raise ValueError('堆内最多保留 128 项')  # @- 输入校验未通过，堆内最多保留 128 项。
                value = int(op[1])  # @28
                self.push(heap, value, minimum)  # @29
            elif cmd == 'drain':  # @30
                while heap:  # @31
                    self.pop(heap, minimum, out)  # @32
            elif cmd == 'top' or cmd == 'pop':  # @34
                if not heap:  # @35
                    raise ValueError('空堆不能执行 ' + cmd)  # @- 指出发生异常的操作及其具体原因。
                if cmd == 'top':  # @36
                    out.append(heap[0])  # @37
                else:  # @38
                    self.pop(heap, minimum, out)  # @39
            else:  # @41
                raise ValueError('可用操作为 build、push、pop、top 或 drain')  # @42
        return out  # @45

    def better(self, x: int, y: int, minimum: bool) -> bool:  # @48
        return x < y if minimum else x > y  # @49

    def push(self, heap: list[int], value: int, minimum: bool) -> None:  # @52
        heap.append(value)  # @53
        child = len(heap) - 1  # @54
        while child > 0:  # @55
            parent = (child - 1) // 2  # @56
            if not self.better(heap[child], heap[parent], minimum):  # @57
                break  # @- 结束当前循环，转到循环之后。
            heap[parent], heap[child] = heap[child], heap[parent]  # @58
            child = parent  # @59
        return  # @61

    def pop(self, heap: list[int], minimum: bool, out: list[int]) -> None:  # @64
        root = heap[0]  # @65
        out.append(root)  # @66
        last = heap.pop()  # @67
        if not heap:  # @68
            return  # @69
        heap[0] = last  # @71
        parent = 0  # @72
        while 2 * parent + 1 < len(heap):  # @73
            child = 2 * parent + 1  # @74
            if child + 1 < len(heap) and self.better(heap[child + 1], heap[child], minimum):  # @75
                child += 1  # @76
            if not self.better(heap[child], heap[parent], minimum):  # @78
                break  # @- 结束当前循环，转到循环之后。
            heap[parent], heap[child] = heap[child], heap[parent]  # @79
            parent = child  # @80
        return  # @82
# %%
def solve(data, s):
    a = data.ints()
    mode = data.line().strip()
    data.check(mode == 'min' or mode == 'max', '第二行应填写 min 或 max')
    ops = data.operations()
    return s.drainHeap(a, mode == 'min') if len(ops) == 0 else s.editHeap(a, mode == 'min', ops)
