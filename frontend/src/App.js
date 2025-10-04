import React from 'react';
import './App.css';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { Toaster } from './components/ui/toaster';

// Components
import Navigation from './components/Navigation';
import Hero from './components/Hero';
import Skills from './components/Skills';
import Projects from './components/Projects';
import Experience from './components/Experience';
import Education from './components/Education';
import Contact from './components/Contact';
import Footer from './components/Footer';
import ErrorBoundary from './components/ErrorBoundary';
import { PageLoadingSpinner } from './components/LoadingSpinner';

// Hooks
import usePortfolio from './hooks/usePortfolio';

const Portfolio = () => {
  const { portfolioData, loading, error } = usePortfolio();

  if (loading) {
    return <PageLoadingSpinner />;
  }

  if (error) {
    console.error('Portfolio loading error:', error);
  }

  // If no data available, show error message but continue with fallback
  if (!portfolioData) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900 flex items-center justify-center text-white">
        <div className="text-center">
          <h1 className="text-4xl font-bold mb-4">Portfolio Unavailable</h1>
          <p className="text-xl text-gray-400">Unable to load portfolio data. Please try again later.</p>
        </div>
      </div>
    );
  }

  return (
    <ErrorBoundary>
      <div className="min-h-screen">
        <Navigation data={portfolioData} />
        
        <main>
          <section id="hero">
            <Hero data={portfolioData} />
          </section>
          
          <section id="skills">
            <Skills data={portfolioData} />
          </section>
          
          <section id="projects">
            <Projects data={portfolioData} />
          </section>
          
          <section id="experience">
            <Experience data={portfolioData} />
          </section>
          
          <section id="education">
            <Education data={portfolioData} />
          </section>
          
          <section id="contact">
            <Contact data={portfolioData} />
          </section>
        </main>
        
        <Footer data={portfolioData} />
        <Toaster />
      </div>
    </ErrorBoundary>
  );
};

function App() {
  return (
    <div className="App">
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<Portfolio />} />
        </Routes>
      </BrowserRouter>
    </div>
  );
}

export default App;
