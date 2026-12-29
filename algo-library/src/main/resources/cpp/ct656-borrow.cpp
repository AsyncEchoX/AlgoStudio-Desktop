class Solution {
public:
    string subtract36(string a, string b) { // @5
        string alphabet = "0123456789abcdefghijklmnopqrstuvwxyz"; // @6
        int i = 0, j = 0; // @7
        while (i+1 < int(a.size()) && a[i] == '0') { // @8
            i++; // @9
        }
        while (j+1 < int(b.size()) && b[j] == '0') { // @11
            j++; // @12
        }
        a = a.substr(i); // @14
        b = b.substr(j); // @15
        bool neg = a.size()<b.size() || (a.size()==b.size() && a<b); // @16
        if (neg) { // @17
            string temp = a; // @18
            a = b; // @19
            b = temp; // @20
        }
        int n = int(a.size()); // @22
        b = string(n-b.size(),'0') + b; // @23
        string out(n,'0'); // @24
        int borrow = 0; // @25
        for (int pos = n-1; pos >= 0; pos--) { // @26
            int x = int(alphabet.find(a[pos])); // @27
            int y = int(alphabet.find(b[pos])); // @28
            int value = x-y-borrow; // @29
            borrow = 0; // @30
            if (value < 0) { // @31
                value += 36; // @32
                borrow = 1; // @33
            }
            out[pos] = alphabet[value]; // @35
        }
        int first = 0; // @37
        while (first+1 < n && out[first] == '0') { // @38
            first++; // @39
        }
        string result = (neg ? "-" : "") + out.substr(first); // @41
        return result; // @42
    }
};
%%
auto a = in.line();
auto b = in.line();
in.check(1 <= int(a.size()) && int(a.size()) <= 80, "a 长度应在 1 到 80 之间。"s);
for (char symbol : a) {
    in.check("0123456789abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(1 <= int(b.size()) && int(b.size()) <= 80, "b 长度应在 1 到 80 之间。"s);
for (char symbol : b) {
    in.check("0123456789abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.subtract36(a, b);
