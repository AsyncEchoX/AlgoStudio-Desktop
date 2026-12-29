using System;
using System.Runtime.InteropServices;
using System.Runtime.InteropServices.ComTypes;
using System.Text;

// Use Shell Link's UTF-16 interface for both the localized shortcut name and the
// user's application directory. No Windows Script Host dependency or command string.
internal static class ShortcutFile {
    [ComImport, Guid("00021401-0000-0000-C000-000000000046")]
    private class ShellLink { }

    // IShellLinkW uses a vtable. Keep all preceding methods in their SDK order.
    [ComImport, Guid("000214F9-0000-0000-C000-000000000046")]
    [InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
    private interface IShellLinkW {
        void GetPath([Out, MarshalAs(UnmanagedType.LPWStr)] StringBuilder path, int capacity, IntPtr findData, uint flags);
        void GetIDList(out IntPtr list);
        void SetIDList(IntPtr list);
        void GetDescription([Out, MarshalAs(UnmanagedType.LPWStr)] StringBuilder text, int capacity);
        void SetDescription([MarshalAs(UnmanagedType.LPWStr)] string text);
        void GetWorkingDirectory([Out, MarshalAs(UnmanagedType.LPWStr)] StringBuilder directory, int capacity);
        void SetWorkingDirectory([MarshalAs(UnmanagedType.LPWStr)] string directory);
        void GetArguments([Out, MarshalAs(UnmanagedType.LPWStr)] StringBuilder arguments, int capacity);
        void SetArguments([MarshalAs(UnmanagedType.LPWStr)] string arguments);
        void GetHotkey(out ushort key);
        void SetHotkey(ushort key);
        void GetShowCmd(out int command);
        void SetShowCmd(int command);
        void GetIconLocation([Out, MarshalAs(UnmanagedType.LPWStr)] StringBuilder file, int capacity, out int index);
        void SetIconLocation([MarshalAs(UnmanagedType.LPWStr)] string file, int index);
        void SetRelativePath([MarshalAs(UnmanagedType.LPWStr)] string path, uint reserved);
        void Resolve(IntPtr window, uint flags);
        void SetPath([MarshalAs(UnmanagedType.LPWStr)] string file);
    }

    // Read the stored path without searching for or launching a missing target.
    // During uninstall the verified application file may already have been removed.
    internal static string Target(string path) {
        var link=(IShellLinkW)new ShellLink();
        try {
            ((IPersistFile)link).Load(path,0);
            var stored=new StringBuilder(32768);
            const uint SLGP_RAWPATH=4;
            link.GetPath(stored,stored.Capacity,IntPtr.Zero,SLGP_RAWPATH);
            return stored.ToString();
        } finally { Marshal.FinalReleaseComObject(link); }
    }

    internal static void Create(string path,string program,string folder) {
        // A new object starts without arguments, including on an upgrade of our own link.
        var link=(IShellLinkW)new ShellLink();
        try {
            link.SetPath(program);
            link.SetWorkingDirectory(folder);
            link.SetDescription("Java 21、C++20 和 Python 3.14 算法动画和调试");
            link.SetIconLocation(program,0);
            link.SetShowCmd(1);
            ((IPersistFile)link).Save(path,true);
        } finally { Marshal.FinalReleaseComObject(link); }
    }
}
