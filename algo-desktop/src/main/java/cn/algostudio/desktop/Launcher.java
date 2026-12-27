package cn.algostudio.desktop;

/** Ordinary launcher avoids the Java launcher special case for an Application subclass on a class path. */
public final class Launcher {
    private Launcher(){}
    public static void main(String[] args) throws Exception {
        PackageCheck.configure(args);
        javafx.application.Application.launch(AlgoStudio.class,args);
    }
}
