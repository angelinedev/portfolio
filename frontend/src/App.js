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

// Mock Data
import { portfolioData } from './mock/portfolioData';

const Portfolio = () => {
  return (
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
