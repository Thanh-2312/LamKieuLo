"use client";

import { useState } from "react";
import AppShell from "../components/emerald/AppShell";
import type { PageId } from "../components/emerald/types";
import CvPlaceholderView from "../components/emerald/views/CvPlaceholderView";
import InterviewView from "../components/emerald/views/InterviewView";
import JobsView from "../components/emerald/views/JobsView";
import LandingView from "../components/emerald/views/LandingView";

export default function App() {
  const [currentPage, setPage] = useState<PageId>("landing");

  const renderContent = () => {
    switch (currentPage) {
      case "jobs":
        return <JobsView />;
      case "interview":
        return <InterviewView />;
      case "cv":
        return <CvPlaceholderView setPage={setPage} />;
      default:
        return <LandingView setPage={setPage} />;
    }
  };

  return <AppShell currentPage={currentPage} setPage={setPage}>{renderContent()}</AppShell>;
}
