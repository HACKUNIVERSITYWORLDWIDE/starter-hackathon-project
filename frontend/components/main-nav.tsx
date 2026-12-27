"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { sections } from "@/lib/sections";

export function MainNav() {
  const pathname = usePathname();

  return (
    <nav aria-label="Main" className="mt-4 md:mt-8">
      <ul className="flex flex-wrap gap-1 md:flex-col">
        {Object.entries(sections).map(([id, { title }]) => {
          const href = `/${id}`;
          const active = pathname === href || pathname.startsWith(`${href}/`);
          return (
            <li key={id}>
              <Link
                href={href}
                aria-current={active ? "page" : undefined}
                className={`block rounded px-3 py-2 text-sm ${
                  active ? "bg-line font-medium text-accent" : "text-muted hover:text-ink"
                }`}
              >
                {title}
              </Link>
            </li>
          );
        })}
      </ul>
    </nav>
  );
}
