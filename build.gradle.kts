import org.gradle.api.tasks.testing.logging.TestExceptionFormat

plugins { base }
allprojects {
    group = "cn.algostudio"
    version = "1.3.0"
    repositories {
        val kit = providers.gradleProperty("algoMaven").orNull
        if (kit == null) mavenCentral() else maven {
            url = uri(file(kit))
            metadataSources { gradleMetadata(); mavenPom(); artifact() }
        }
    }
}
subprojects {
    apply(plugin = "java-library")
    extensions.configure<JavaPluginExtension> {
        sourceCompatibility = JavaVersion.VERSION_21
        targetCompatibility = JavaVersion.VERSION_21
    }
    tasks.withType<JavaCompile>().configureEach {
        options.encoding = "UTF-8"
        options.release.set(21)
        options.compilerArgs.add("-parameters")
    }
    dependencies {
        "testImplementation"(platform("org.junit:junit-bom:5.12.2"))
        "testImplementation"("org.junit.jupiter:junit-jupiter")
        "testRuntimeOnly"("org.junit.platform:junit-platform-launcher")
    }
    tasks.withType<Test>().configureEach {
        useJUnitPlatform()
        failOnNoDiscoveredTests.set(false)
        maxHeapSize = "1024m"
        systemProperty("file.encoding", "UTF-8")
        testLogging { exceptionFormat = TestExceptionFormat.FULL }
    }
    if (name != "algo-core") dependencies { "api"(project(":algo-core")) }
    if (name in listOf("algo-desktop", "algo-debugger", "algo-renderer")) {
        dependencies {
            for (part in listOf("base", "graphics", "controls")) {
                "api"("org.openjfx:javafx-$part:21.0.8:win") { isTransitive = false }
            }
        }
    }
}
project(":algo-library") { dependencies { "api"(project(":algo-engine")) } }
// These snapshots compare every ARGB pixel after undo, zoom and theme changes.
// Use the same JavaFX backend on developer machines and Windows CI runners.
project(":algo-renderer") {
    tasks.withType<Test>().configureEach {
        systemProperty("prism.order", "sw")
        systemProperty("java.awt.headless", "true")
    }
}
project(":algo-debugger") {
    dependencies {
        "api"("org.fxmisc.richtext:richtextfx:0.11.5")
        "api"(project(":algo-renderer"))
    }
}
project(":algo-storage") {
    dependencies {
        "implementation"("org.xerial:sqlite-jdbc:3.49.1.0")
        "runtimeOnly"("org.slf4j:slf4j-nop:1.7.36")
        "implementation"("com.google.code.gson:gson:2.12.1")
    }
}
project(":algo-desktop") {
    apply(plugin = "application")
    extensions.configure<JavaApplication> {
        mainClass.set("cn.algostudio.desktop.Launcher")
        applicationDefaultJvmArgs = listOf("-Dfile.encoding=UTF-8", "--add-modules=jdk.compiler,jdk.jdi")
    }
    dependencies {
        for (m in listOf("engine", "renderer", "library", "debugger", "storage")) "api"(project(":algo-$m"))
        "implementation"("com.google.code.gson:gson:2.12.1")
    }
    tasks.register<Sync>("stage") {
        dependsOn("jar")
        from(tasks.named("jar"))
        from(configurations.getByName("runtimeClasspath"))
        into(layout.buildDirectory.dir("stage"))
    }
}
project(":algo-tests") { dependencies { "testImplementation"(project(":algo-desktop")) } }

val nativeEnabled=providers.gradleProperty("withCpp").orElse("false").map { it=="true" }
val cppDir=providers.environmentVariable("ALGOSTUDIO_CPP_HOME")
    .orElse(layout.buildDirectory.dir("toolchain/cpp").map { it.asFile.absolutePath })
val runner=project(":algo-library").layout.buildDirectory.file("cpp/algostudio-lessons.exe")
subprojects {
    tasks.withType<Test>().configureEach {
        if(nativeEnabled.get()){
            dependsOn(":algo-library:compileNative")
            systemProperty("algostudio.cpp.home",cppDir.get())
            systemProperty("algostudio.cpp.runner",runner.get().asFile.absolutePath)
        }
    }
}
project(":algo-desktop"){
    tasks.named<JavaExec>("run") {
        dependsOn(":algo-library:compileNative")
        val runtime=project.the<SourceSetContainer>()["main"].runtimeClasspath
        val modules=runtime.filter { it.name.startsWith("javafx-") && it.name.endsWith("-win.jar") }
        classpath=runtime.minus(modules)
        jvmArgumentProviders.add(CommandLineArgumentProvider { listOf("--module-path",modules.asPath,"--add-modules=javafx.controls") })
        systemProperty("algostudio.cpp.home",cppDir.get())
        systemProperty("algostudio.cpp.runner",runner.get().asFile.absolutePath)
    }
}

project(":algo-tests") {
    tasks.withType<JavaExec>().matching { it.name.startsWith("auditScale") }.configureEach {
        if (nativeEnabled.get()) {
            dependsOn(":algo-library:compileNative")
            systemProperty("algostudio.cpp.home", cppDir.get())
            systemProperty("algostudio.cpp.runner", runner.get().asFile.absolutePath)
        }
    }
    tasks.register<JavaExec>("auditRenderer") {
        group="verification"
        description="Exercise every example through the three JavaFX canvas layouts and capture audit counts."
        dependsOn(tasks.named("testClasses"))
        val runtime=project.the<SourceSetContainer>()["test"].runtimeClasspath
        val modules=runtime.filter { it.name.startsWith("javafx-") && it.name.endsWith("-win.jar") }
        classpath=runtime.minus(modules)
        jvmArgumentProviders.add(CommandLineArgumentProvider { listOf("--module-path",modules.asPath,"--add-modules=javafx.controls") })
        mainClass.set("cn.algostudio.renderer.RendererAudit")
        maxHeapSize="1024m"
        jvmArgs("-XX:ActiveProcessorCount=2","-Dfile.encoding=UTF-8","-Dstdout.encoding=UTF-8","-Dstderr.encoding=UTF-8")
        mustRunAfter(rootProject.subprojects.map { it.tasks.named("test") })
        args(layout.buildDirectory.file("reports/renderer-audit.txt").get().asFile.absolutePath)
    }
}
