import React, { useState, useEffect } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { Progress } from './ui/progress';
import { Code, Globe, Gamepad2, Cloud, BarChart3, Wrench } from 'lucide-react';

const skillIcons = {
  'Programming': Code,
  'Web Development': Globe,
  'Game Development': Gamepad2,
  'Cloud & DevOps': Cloud,
  'Data Science': BarChart3,
  'Tools': Wrench
};

const skillColors = {
  'Programming': 'from-blue-600 to-blue-400',
  'Web Development': 'from-emerald-600 to-emerald-400',
  'Game Development': 'from-purple-600 to-purple-400',
  'Cloud & DevOps': 'from-orange-600 to-orange-400',
  'Data Science': 'from-pink-600 to-pink-400',
  'Tools': 'from-cyan-600 to-cyan-400'
};

const Skills = ({ data }) => {
  const [animatedLevels, setAnimatedLevels] = useState({});
  const [isVisible, setIsVisible] = useState(false);

  useEffect(() => {
    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          setIsVisible(true);
          // Animate skill levels with staggered timing
          data.skills.forEach((skill, index) => {
            setTimeout(() => {
              setAnimatedLevels(prev => ({
                ...prev,
                [skill.category]: skill.level
              }));
            }, index * 200);
          });
        }
      },
      { threshold: 0.3 }
    );

    const element = document.getElementById('skills-section');
    if (element) observer.observe(element);

    return () => observer.disconnect();
  }, [data.skills]);

  return (
    <section id="skills-section" className="py-20 bg-gradient-to-br from-slate-900 via-gray-900 to-slate-900">
      <div className="container mx-auto px-6">
        <div className="text-center mb-16">
          <h2 className="text-4xl lg:text-5xl font-bold text-white mb-4">
            Technical <span className="bg-gradient-to-r from-blue-400 to-emerald-400 bg-clip-text text-transparent">Expertise</span>
          </h2>
          <p className="text-xl text-gray-400 max-w-2xl mx-auto">
            A comprehensive toolkit spanning full-stack development, game design, and cloud technologies
          </p>
        </div>

        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
          {data.skills.map((skill, index) => {
            const IconComponent = skillIcons[skill.category];
            const colorGradient = skillColors[skill.category];
            const animatedLevel = animatedLevels[skill.category] || 0;
            
            return (
              <Card 
                key={skill.category} 
                className={`group bg-gray-800/50 border-gray-700 backdrop-blur-sm hover:bg-gray-800/70 hover:shadow-2xl transition-all duration-500 transform hover:-translate-y-2 overflow-hidden ${
                  isVisible ? 'animate-fade-in-up' : 'opacity-0'
                }`}
                style={{ animationDelay: `${index * 100}ms` }}
              >
                <CardHeader className="pb-4">
                  <div className="flex items-center space-x-3">
                    <div className={`p-3 rounded-xl bg-gradient-to-r ${colorGradient} text-white group-hover:scale-110 transition-transform duration-300`}>
                      <IconComponent className="w-6 h-6" />
                    </div>
                    <CardTitle className="text-lg font-semibold text-white group-hover:text-blue-400 transition-colors duration-300">
                      {skill.category}
                    </CardTitle>
                  </div>
                </CardHeader>
                
                <CardContent>
                  <div className="space-y-4">
                    <div className="flex flex-wrap gap-2 mb-4">
                      {skill.items.map((item, itemIndex) => (
                        <span 
                          key={item}
                          className={`px-3 py-1 text-xs font-medium rounded-full bg-gradient-to-r ${colorGradient} text-white transform hover:scale-105 transition-transform duration-200 cursor-default`}
                          style={{ animationDelay: `${(index * 100) + (itemIndex * 50)}ms` }}
                        >
                          {item}
                        </span>
                      ))}
                    </div>
                    
                    <div className="space-y-2">
                      <div className="flex justify-between text-sm font-medium text-gray-300">
                        <span>Proficiency</span>
                        <span>{animatedLevel}%</span>
                      </div>
                      <Progress 
                        value={animatedLevel} 
                        className="h-2 bg-gray-700"
                      />
                    </div>
                  </div>
                </CardContent>
              </Card>
            );
          })}
        </div>
      </div>
      
      <style jsx>{`
        @keyframes fade-in-up {
          from {
            opacity: 0;
            transform: translateY(30px);
          }
          to {
            opacity: 1;
            transform: translateY(0);
          }
        }
        
        .animate-fade-in-up {
          animation: fade-in-up 0.6s ease-out forwards;
        }
      `}</style>
    </section>
  );
};

export default Skills;