import React, { useState } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { Badge } from './ui/badge';
import { Building, MapPin, Calendar, Briefcase, Code, Cloud, Gamepad2 } from 'lucide-react';

const typeIcons = {
  fullstack: Code,
  devops: Cloud,
  gamedev: Gamepad2
};

const typeColors = {
  fullstack: 'from-blue-600 to-blue-400',
  devops: 'from-orange-600 to-orange-400',
  gamedev: 'from-purple-600 to-purple-400'
};

const Experience = ({ data }) => {
  const [selectedExperience, setSelectedExperience] = useState(null);
  
  return (
    <section className="py-20 bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900">
      <div className="container mx-auto px-6">
        <div className="text-center mb-16">
          <h2 className="text-4xl lg:text-5xl font-bold text-white mb-4">
            Professional <span className="bg-gradient-to-r from-emerald-400 to-blue-400 bg-clip-text text-transparent">Journey</span>
          </h2>
          <p className="text-xl text-gray-400 max-w-2xl mx-auto">
            Gaining hands-on experience across diverse technology domains through impactful internships
          </p>
        </div>

        <div className="max-w-4xl mx-auto">
          {/* Timeline */}
          <div className="relative">
            {/* Timeline line */}
            <div className="absolute left-8 top-0 bottom-0 w-0.5 bg-gradient-to-b from-blue-500 via-emerald-500 to-purple-500"></div>
            
            <div className="space-y-8">
              {data.experience.map((exp, index) => {
                const IconComponent = typeIcons[exp.type];
                const colorGradient = typeColors[exp.type];
                
                return (
                  <div key={exp.id} className="relative flex items-start space-x-8 group">
                    {/* Timeline dot */}
                    <div className={`relative z-10 flex-shrink-0 w-16 h-16 bg-gradient-to-r ${colorGradient} rounded-full flex items-center justify-center shadow-lg group-hover:scale-110 transition-transform duration-300`}>
                      <IconComponent className="w-8 h-8 text-white" />
                    </div>
                    
                    {/* Content card */}
                    <Card 
                      className={`flex-1 bg-gray-800/50 border-gray-700 backdrop-blur-sm hover:bg-gray-800/70 hover:shadow-2xl transition-all duration-500 transform hover:-translate-y-1 cursor-pointer ${
                        selectedExperience === exp.id ? 'ring-2 ring-blue-400 shadow-xl' : ''
                      }`}
                      onClick={() => setSelectedExperience(selectedExperience === exp.id ? null : exp.id)}
                    >
                      <CardHeader className="pb-4">
                        <div className="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-4">
                          <div>
                            <CardTitle className="text-xl text-white mb-2 flex items-center group-hover:text-blue-400 transition-colors duration-300">
                              <Briefcase className="w-5 h-5 mr-2 text-blue-400" />
                              {exp.title}
                            </CardTitle>
                            
                            <div className="space-y-2">
                              <div className="flex items-center text-gray-300">
                                <Building className="w-4 h-4 mr-2" />
                                <span className="font-medium">{exp.company}</span>
                              </div>
                              
                              <div className="flex flex-wrap gap-4 text-sm text-gray-400">
                                <div className="flex items-center">
                                  <MapPin className="w-4 h-4 mr-1" />
                                  {exp.location}
                                </div>
                                <div className="flex items-center">
                                  <Calendar className="w-4 h-4 mr-1" />
                                  {exp.duration}
                                </div>
                              </div>
                            </div>
                          </div>
                          
                          <div className="flex-shrink-0">
                            <Badge 
                              className={`bg-gradient-to-r ${colorGradient} text-white border-0 px-3 py-1`}
                            >
                              {exp.type.charAt(0).toUpperCase() + exp.type.slice(1).replace(/([A-Z])/g, ' $1')}
                            </Badge>
                          </div>
                        </div>
                      </CardHeader>
                      
                      <CardContent>
                        <p className="text-gray-300 leading-relaxed">
                          {exp.description}
                        </p>
                        
                        {selectedExperience === exp.id && (
                          <div className="mt-4 p-4 bg-gray-700/50 rounded-lg animate-fade-in">
                            <h4 className="font-semibold text-white mb-2">Key Achievements</h4>
                            <ul className="text-sm text-gray-300 space-y-1">
                              {exp.type === 'gamedev' && (
                                <>
                                  <li>• 20% increase in user engagement through optimized gameplay</li>
                                  <li>• 15% reduction in gameplay bugs through collaborative development</li>
                                  <li>• Improved coding efficiency and gameplay mechanics</li>
                                </>
                              )}
                              {exp.type === 'devops' && (
                                <>
                                  <li>• Implemented automated deployment pipelines</li>
                                  <li>• Enhanced system reliability and scalability</li>
                                  <li>• Supported sprint planning and milestone tracking</li>
                                </>
                              )}
                              {exp.type === 'fullstack' && (
                                <>
                                  <li>• Collaborated on front-end and back-end technologies</li>
                                  <li>• Worked within cross-functional teams</li>
                                  <li>• Explored foundational full-stack principles</li>
                                </>
                              )}
                            </ul>
                          </div>
                        )}
                      </CardContent>
                    </Card>
                  </div>
                );
              })}
            </div>
          </div>
        </div>
      </div>
      
      <style jsx>{`
        @keyframes fade-in {
          from {
            opacity: 0;
            transform: translateY(10px);
          }
          to {
            opacity: 1;
            transform: translateY(0);
          }
        }
        
        .animate-fade-in {
          animation: fade-in 0.3s ease-out;
        }
      `}</style>
    </section>
  );
};

export default Experience;