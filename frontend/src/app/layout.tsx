import "./globals.css";
import Sidebar from "@/components/Sidebar";
import Header from "@/components/Header";
import RightPanel from "@/components/RightPanel";
import BottomFeed from "@/components/BottomFeed";
import CommandPalette from "@/components/CommandPalette";

export const metadata = {
  title: "DRISHTI — Investigative Intelligence Operating System",
  description: "Karnataka State Police Investigative Intelligence Platform",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" className="dark">
      <body className="bg-background text-textPrimary antialiased flex h-screen overflow-hidden">
        <Sidebar />
        <div className="flex-1 flex flex-col min-w-0 overflow-hidden">
          <Header />
          <div className="flex flex-1 overflow-hidden">
            <main className="flex-1 overflow-y-auto bg-background">
              {children}
            </main>
            <RightPanel />
          </div>
          <BottomFeed />
        </div>
        <CommandPalette />
      </body>
    </html>
  );
}
