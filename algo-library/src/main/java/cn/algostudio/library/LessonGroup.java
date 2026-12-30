package cn.algostudio.library;

import cn.algostudio.core.Lesson;
import java.util.*;

/** Switchable solutions with a common input format and a documented preferred method. */
public interface LessonGroup {
    String lessonId();
    String title();
    String category();
    String rationale();
    int difficulty();
    List<CodeTop.Method> methods();
    String heading();

    default String originalId() { return lessonId(); }
    default Lesson lesson() { return Catalog.get(lessonId()); }
    default String level() { return List.of("简单","中等","困难").get(difficulty()-1); }
    default String method() { return methods().getFirst().name(); }
    default String nameOf(String id) {
        return methods().stream().filter(m->m.id().equals(id)).findFirst().orElseThrow().name();
    }
    default boolean preferred(String id) { return lessonId().equals(id); }
    default String description(String id) {
        return heading()+" · "+level()+"\n"+category()+" · 最优解 · "+method()
            +(preferred(id)?"":"\n当前解法 · "+nameOf(id));
    }
    static Optional<LessonGroup> of(String lessonId) {
        return CodeTop.forProblem(lessonId).<LessonGroup>map(e->e)
            .or(()->Optional.ofNullable(LeetCode.supplement(lessonId)));
    }
}
