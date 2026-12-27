// Linked as a separate translation unit. No macros or line changes in the student's main.cpp.
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <cstdio>
#include <cstdlib>
#include <io.h>
#include <fcntl.h>

namespace {
    void fail(unsigned code) {
        TerminateProcess(GetCurrentProcess(), code);
        std::abort();
    }

    void prepare() __attribute__((constructor(101)));
    void prepare() {
        SetErrorMode(SEM_FAILCRITICALERRORS | SEM_NOGPFAULTERRORBOX | SEM_NOOPENFILEERRORBOX);
        // Keep the job handle open until process teardown. The OS closes the job and its dependants.
        HANDLE job = CreateJobObjectW(nullptr, nullptr);
        JOBOBJECT_EXTENDED_LIMIT_INFORMATION policy{};
        policy.BasicLimitInformation.LimitFlags = JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE |
                JOB_OBJECT_LIMIT_PROCESS_MEMORY | JOB_OBJECT_LIMIT_JOB_MEMORY;
        policy.ProcessMemoryLimit = policy.JobMemoryLimit = 256ULL * 1024 * 1024;
        if (!job || !SetInformationJobObject(job, JobObjectExtendedLimitInformation, &policy, sizeof policy) ||
                !AssignProcessToJobObject(job, GetCurrentProcess())) fail(0x0A510123);

        // Under GDB the debugger owns its stdin/stdout pipes. Keep program I/O wholly separate.
        if (@REDIRECT@) {
            if (!std::freopen("studio.in", "rb", stdin) || !std::freopen("studio.out", "wb", stdout)
                    || !std::freopen("studio.err", "wb", stderr)) fail(0x0A510124);
            std::setvbuf(stdout, nullptr, _IONBF, 0);
            std::setvbuf(stderr, nullptr, _IONBF, 0);
        }
    }
}
