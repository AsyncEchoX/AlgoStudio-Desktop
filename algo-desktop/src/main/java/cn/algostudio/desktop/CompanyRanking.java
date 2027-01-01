package cn.algostudio.desktop;

import cn.algostudio.library.CodeTop;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.util.*;

/** CodeTop company filters use their own source order and frequency, never the report sample. */
final class CompanyRanking {
    static final String DATE = "2026-12-31";
    record Ranked(String company, int rank, int frequency, CodeTop.Entry problem, String keywords) {
        boolean matches(String keyword) {
            String needle = NowcoderBank.normal(keyword);
            if (needle.isEmpty()) return true;
            if (needle.matches("(?:lc)?\\d+")) return problem.key().equals(needle.replaceFirst("^lc", ""));
            if (needle.matches("#\\d+")) return needle.equals("#" + rank);
            return keywords.contains(needle);
        }
    }
    record Company(int id, String name, List<Ranked> rows) {
        int count(int difficulty) {
            return (int)rows.stream().filter(r -> r.problem().difficulty() == difficulty).count();
        }
        boolean matches(String query) {
            String names = switch (name) {
                case "bilibili" -> "哔哩哔哩 B站";
                case "虾皮" -> "Shopee";
                case "微软" -> "Microsoft";
                case "字节跳动" -> "ByteDance";
                case "亚马逊" -> "Amazon";
                case "拼多多" -> "PDD";
                case "腾讯" -> "Tencent";
                case "京东" -> "JD";
                default -> "";
            };
            return NowcoderBank.normal(name + " " + names).contains(NowcoderBank.normal(query));
        }
    }
    private final List<Company> companies;
    private final Map<String,List<Ranked>> cross;
    static CompanyRanking load() {
        try (var in = Objects.requireNonNull(CompanyRanking.class.getResourceAsStream("/codetop-companies.tsv"));
             var reader = new BufferedReader(new InputStreamReader(in, StandardCharsets.UTF_8))) {
            var table = new CompanyRanking(reader.lines().skip(1).toList());
            if (table.companies.size() != 22) throw new IllegalArgumentException("公司榜快照不完整");
            return table;
        } catch (IOException ex) { throw new UncheckedIOException(ex); }
    }

    CompanyRanking(List<String> lines) {
        var lookup = new HashMap<String,CodeTop.Entry>();
        var words = new HashMap<String,String>();
        for (var problem : CodeTop.all()) {
            lookup.put(problem.key(), problem);
            words.put(problem.key(), NowcoderBank.normal(problem.key() + " " + problem.title() + " "
                    + problem.sourceTitle() + " " + problem.category() + " " + problem.method()));
        }
        var names = new LinkedHashMap<String,Integer>();
        var grouped = new LinkedHashMap<String,List<Ranked>>();
        var all = new HashMap<String,List<Ranked>>();
        var pairs = new HashSet<String>();
        for (String line : lines) {
            var v = line.split("\t", -1);
            if (v.length != 5) throw new IllegalArgumentException("公司榜字段数量不符");
            int id = Integer.parseInt(v[0]), rank = Integer.parseInt(v[2]), frequency = Integer.parseInt(v[4]);
            String name = v[1], key = v[3];
            var problem = lookup.get(key);
            names.putIfAbsent(name, id);
            var rows = grouped.computeIfAbsent(name, k -> new ArrayList<>());
            if (problem == null || name.isBlank() || id < 1 || names.get(name) != id
                    || rank != rows.size() + 1 || frequency < 1 || !pairs.add(id + "/" + key)
                    || !rows.isEmpty() && rows.getLast().frequency() < frequency)
                throw new IllegalArgumentException("公司榜记录不一致 · " + name + " / " + key);
            var row = new Ranked(name, rank, frequency, problem, words.get(key));
            rows.add(row);
            all.computeIfAbsent(key, k -> new ArrayList<>()).add(row);
        }
        if (new HashSet<>(names.values()).size() != names.size())
            throw new IllegalArgumentException("公司编号重复");
        companies = names.entrySet().stream().map(c -> new Company(c.getValue(), c.getKey(),
                List.copyOf(grouped.get(c.getKey())))).toList();
        all.replaceAll((key, list) -> list.stream().sorted(Comparator.comparingInt(Ranked::frequency).reversed()
                .thenComparingInt(Ranked::rank).thenComparing(Ranked::company)).toList());
        cross = Map.copyOf(all);
    }
    List<Company> companies() { return companies; }
    List<Ranked> across(String key) { return cross.getOrDefault(key, List.of()); }
    int questionCount() { return cross.size(); }
    int rowCount() { return companies.stream().mapToInt(c -> c.rows().size()).sum(); }
}
