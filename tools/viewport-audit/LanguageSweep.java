package cn.algostudio.audit;

import cn.algostudio.core.Language;
import cn.algostudio.core.Lesson;
import cn.algostudio.debugger.JavaEditor;
import cn.algostudio.library.Catalog;
import cn.algostudio.library.CppCatalog;

import java.nio.file.Path;

/** Stress the actual language-specific listing and line map. Runtime parity is tested separately. */
public final class LanguageSweep {
    private static final int[] FONTS = {12,14,16,18,20,24,10,30};

    private static String listing(Lesson lesson, Language language, boolean acm, boolean notes) {
        var code = acm ? lesson.acm() : lesson.solution();
        if (!notes) return code;
        var lines = code.split("\n", -1);
        String marker = language == Language.PYTHON ? "  # " : "  // ";
        lesson.notes().forEach((n, text) -> {
            if (n > 0 && n <= lines.length && !lines[n-1].isBlank() && !text.isBlank())
                lines[n-1] += marker + text.replace('\n',' ').replace('\r',' ');
        });
        return String.join("\n", lines);
    }

    private static void check(ViewportAudit test, Language language) throws Exception {
        int count = 0, expected = 0;
        for (var lesson : Catalog.all()) {
            int slot = count++;
            // Render every language against the same semantic input and viewport sequence.
            var t = lesson.algorithm().run(lesson.examples().getFirst().input());
            var translated = Catalog.get(lesson.id(), language);
            boolean acm = slot % 3 == 1, notes = slot % 4 == 1 || slot % 5 == 0;
            String source = listing(translated, language, acm, notes);
            String mode = (acm ? "ACM" : "Solution") + (notes ? "+notes" : "");
            int[] jumps = {0, t.size()-1, t.size()/2, 0, t.size()-1};
            expected += t.size() + jumps.length;
            test.fixture(() -> {
                var editor = new JavaEditor();
                editor.setLanguage(language);
                editor.setWrapText(slot % 11 != 2);
                editor.setCode(source);
                if (editor.language() != language) throw new AssertionError("Language " + lesson.id());
                try (var view = test.new View(editor, "catalog", language.name(), lesson.id(), mode, slot % 3,
                        FONTS[slot % FONTS.length], 236 + slot % 110, 110 + slot % 97)) {
                    for (int s = 0; s < t.size() + jumps.length; s++) {
                        int i = s < t.size() ? s : jumps[s - t.size()];
                        int line = CppCatalog.sourcePosition(lesson.id(), t, i).line(language);
                        view.step(i, line, 235 + (s * 41 + slot * 11) % 118, 90 + (slot * 29 + s * 31) % 122);
                    }
                }
            });
        }
        if (count != Catalog.all().size() || test.checks() != expected)
            throw new AssertionError("Incomplete language sweep " + test.checks() + "/" + expected);
    }

    public static void main(String[] args) throws Exception {
        var language = Language.valueOf(args[1]);
        ViewportAudit.verify(Path.of(args[0]), test -> check(test, language));
    }
}
