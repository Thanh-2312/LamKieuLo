export type PageId = "landing" | "jobs" | "cv" | "interview";

export type JobItem = {
  id: number;
  title: string;
  company: string;
  score: number;
  location: string;
  salary: string;
};

export type InterviewMessage = {
  role: "assistant" | "user";
  content: string;
};
