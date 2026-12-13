// scenarios.js — all messages used in the "Phish or Legit?" game

export const scenarios = [
  {
    id: 1,
    channel: "sms",
    sender: "+998 90 123 45 67",
    text: "Your Click card is blocked. Verify now: click-uz-secure.top/verify",
    isPhish: true,
    redFlags: [
      { part: "click-uz-secure.top", why: "Fake domain. The real site is click.uz" },
      { part: "blocked", why: "Creates panic so you act without thinking" },
    ],
  },

  {
    id: 2,
    channel: "telegram",
    sender: "HR Manager Aziza",
    text: "We have a job for you! We pay 1000 som per day. Just open easy-job-uz.top, choose 3 pictures you like and send them to us.",
    isPhish: true,
    redFlags: [
      { part: "1000 som per day", why: "Easy money for no real work. Too good to be true" },
      { part: "easy-job-uz.top", why: "Unknown link from a stranger. It can steal your Telegram account" },
    ],
  },

  {
    id: 3,
    channel: "telegram",
    sender: "Rayana",          
    text: "Want to go to a cafe for tea tomorrow?",          
    isPhish: false,
    redFlags: [],
    whySafe: "It comes from a friend you know, has no link and does not ask for money or codes.",      
  },
];