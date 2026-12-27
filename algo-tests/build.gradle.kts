plugins { `java-library` }
tasks.withType<Test>().configureEach {
    systemProperty("screens", rootProject.layout.buildDirectory.dir("screens").get().asFile.absolutePath)
    systemProperty("prism.order","sw")
    systemProperty("java.awt.headless","true")
    systemProperty("algostudio.capture", providers.gradleProperty("capture").orElse("false").get())
}

for (pct in listOf(125,150)) {
    tasks.register<JavaExec>("auditScale$pct") {
        group="verification"
        description="Check the Windows JavaFX UI scale at $pct% in an isolated JVM."
        dependsOn(tasks.testClasses)
        mustRunAfter(rootProject.subprojects.map { it.tasks.named("test") })
        val runtime=sourceSets.test.get().runtimeClasspath
        val modules=runtime.filter { it.name.startsWith("javafx-") && it.name.endsWith("-win.jar") }
        classpath=runtime.minus(modules)
        jvmArgumentProviders.add(CommandLineArgumentProvider { listOf("--module-path",modules.asPath,"--add-modules=javafx.controls") })
        mainClass.set("cn.algostudio.desktop.ScaleAudit")
        maxHeapSize="640m"
        val scale=(pct/100.0).toString()
        jvmArgs("-Dglass.win.uiScale=$scale","-Dprism.order=sw","-Djava.awt.headless=true",
            "-XX:ActiveProcessorCount=3","-Dfile.encoding=UTF-8","-Dstdout.encoding=UTF-8","-Dstderr.encoding=UTF-8")
        args(rootProject.layout.buildDirectory.dir("screens/scale-$pct").get().asFile.absolutePath,scale)
    }
}
