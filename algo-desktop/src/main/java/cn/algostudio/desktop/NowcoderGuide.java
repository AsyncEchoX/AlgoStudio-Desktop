package cn.algostudio.desktop;

import com.google.gson.Gson;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.util.*;

/** Self-contained lessons for new tasks. Steps point into each example's own source. */
record NowcoderGuide(String prompt, String idea, String proof, String complexity, String boundary,
                     String form, String reference, List<Example> examples) {
    record Step(int line, String title, String text, InterviewLesson.Picture picture) {}
    record Check(String input, String output) {}
    enum Syntax {
        JAVA("Java", "java"), SQL("SQL", "sql");
        final String label, extension;
        Syntax(String label, String extension) { this.label = label; this.extension = extension; }
    }
    record Example(Syntax language, String variant, String code, List<Step> steps, List<Check> checks, String exercise) {
        boolean sql() { return language == Syntax.SQL; }
        Check demo() { return checks.getFirst(); }
        int nearest(int line, int current) {
            int answer = 0, best = Integer.MAX_VALUE;
            for (int n = 1; n <= steps.size(); n++) {
                int i = (current + n) % steps.size();
                int distance = Math.abs(steps.get(i).line() - line);
                if (distance < best) { best = distance; answer = i; }
            }
            return answer;
        }
    }

    List<String> variants() { return examples.stream().map(Example::variant).distinct().toList(); }
    Example example(String variant) {
        return examples.stream().filter(e -> variant.equals(e.variant()))
                .findFirst().orElseThrow();
    }
    boolean concept() { return form.equals("解答要点"); }
    private static final Set<String> REFERENCE_HOSTS = Set.of(
            "docs.oracle.com", "docs.python.org", "en.cppreference.com", "dev.mysql.com",
            "developer.mozilla.org", "go.dev", "www.sqlite.org", "eel.is", "redis.io",
            "docs.aws.amazon.com", "www.rabbitmq.com", "www.rfc-editor.org", "sre.google",
            "www.gnu.org", "www.postgresql.org", "learn.microsoft.com", "opentelemetry.io",
            "docs.spring.io", "www.istqb.org", "www.w3.org", "www.kernel.org", "www.jenkins.io",
            "java.agentscope.io", "cheatsheetseries.owasp.org", "pages.nist.gov",
            "istqb.org", "aws.amazon.com", "learning.postman.com", "c4model.com", "man7.org",
            "git-scm.com", "docs.docker.com", "html.spec.whatwg.org", "gcc.gnu.org",
            "itanium-cxx-abi.github.io", "axios-http.com", "man.openbsd.org", "docs.junit.org",
            "vitess.io", "arxiv.org", "developer.android.com", "mybatis.org", "kafka.apache.org",
            "rocketmq.apache.org", "pages.cs.wisc.edu", "vuejs.org", "v2.vuejs.org",
            "react.dev", "www.typescriptlang.org", "web.dev", "ocw.mit.edu", "www.selenium.dev",
            "www.slf4j.org", "vite.dev", "webpack.js.org", "legacy.reactjs.org", "sourceware.org",
            "router.vuejs.org", "developers.google.com", "braineaser.com", "nodejs.org", "nextjs.org",
            "www.jacoco.org", "www.elastic.co", "nvlpubs.nist.gov", "developer.chrome.com",
            "redisson.pro", "grpc.io", "playwright.dev", "docs.kernel.org", "www.electronjs.org",
            "doc.qt.io");
    static boolean referenceAllowed(String url) {
        if (url == null || !url.startsWith("https://")) return false;
        try {
            var uri = java.net.URI.create(url);
            if (uri.getHost() == null || uri.getUserInfo() != null || uri.getPort() != -1) return false;
            if ("github.com".equals(uri.getHost())) {
                // GitHub canonicalizes '+' in release tags, for example jdk-21%2B35.
                String path = uri.getRawPath().replace("%2B", "+");
                return uri.getRawQuery() == null
                        && (path.matches("/(?:openjdk/[A-Za-z0-9_.-]+|redisson/redisson)/blob/[a-zA-Z0-9_+./-]+")
                            || path.matches("/ben-manes/caffeine/wiki/(Efficiency|Eviction|Statistics)"))
                        && uri.normalize().equals(uri);
            }
            return REFERENCE_HOSTS.contains(uri.getHost());
        } catch (IllegalArgumentException e) {
            return false;
        }
    }
    static NowcoderGuide load(String id) {
        if (!id.matches("[a-z0-9-]+")) throw new IllegalArgumentException(id);
        String name = "/nowcoder/lessons/" + id + ".json";
        try (var stream = Objects.requireNonNull(NowcoderGuide.class.getResourceAsStream(name), name);
             var reader = new InputStreamReader(stream, StandardCharsets.UTF_8)) {
            return new Gson().fromJson(reader, NowcoderGuide.class);
        } catch (IOException ex) {
            throw new UncheckedIOException(ex);
        }
    }
}
