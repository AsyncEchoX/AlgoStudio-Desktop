package cn.algostudio.core;

import java.util.*;
/** All teaching sources share line positions through the end of the solution class. */
public record Lesson(String id, String name, String topics, int difficulty, int leetcode, String slug,
                     String scenario, String format, String prerequisite, String principle, String proof, String variables,
                     String invariant, String time, String space, String boundary, String mistakes, String pitch,
                     String template, List<Example> examples, String solution, String acm, Map<Integer,String> notes,
                     Algorithm algorithm) {
    public Lesson { examples=List.copyOf(examples); notes=Map.copyOf(notes); }
    public String link() { return slug.isBlank() ? "" : "https://leetcode.cn/problems/"+slug+"/"; }
}
