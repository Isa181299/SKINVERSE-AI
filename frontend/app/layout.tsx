import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "SKINVERSE AI | Your skin, understood",
  description: "A thoughtful space for personalized skincare education and routines.",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
