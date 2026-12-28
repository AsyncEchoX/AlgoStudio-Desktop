package cn.algostudio.core;

/** Course language and persistent key suffix. Existing Java and C++ keys remain valid. */
public enum Language {
    JAVA("Java", "Java 21", "java", "JDI"),
    CPP("C++", "C++20", "cpp", "GDB"),
    PYTHON("Python", "Python 3.14", "py", "sys.settrace");

    private final String label, display, extension, debugger;
    Language(String label, String display, String extension, String debugger) {
        this.label = label;
        this.display = display;
        this.extension = extension;
        this.debugger = debugger;
    }
    public String label() { return label; }
    public String display() { return display; }
    public String extension() { return extension; }
    public String suffix() { return this == JAVA ? "" : "." + extension; }
    public String debugger() { return debugger; }
    public static Language of(boolean cpp) { return cpp ? CPP : JAVA; }
}
