import type { Metadata } from "next";
import "./globals.css";

const url = "https://roast-my-repo.kareemghazal.com";
const title = "roast-my-repo — a funny-but-fair roast of any GitHub repo";
const description =
  "Give it owner/repo; it fetches the repo's facts + README and returns a witty roast, honest strengths, a letter grade, and 3 specific improvements — all grounded in what the repo really is.";

export const metadata: Metadata = {
  metadataBase: new URL(url),
  title,
  description,
  alternates: { canonical: "/" },
  openGraph: {
    type: "website",
    url,
    siteName: "roast-my-repo",
    title,
    description,
    locale: "en_GB",
    images: [{ url: "/og.jpg", width: 1200, height: 630, alt: "roast-my-repo — a funny-but-fair GitHub repo roast" }],
  },
  twitter: { card: "summary_large_image", title, description, images: ["/og.jpg"] },
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
