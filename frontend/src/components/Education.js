import React from 'react';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { Badge } from './ui/badge';
import { GraduationCap, MapPin, Calendar, Award } from 'lucide-react';

const Education = ({ data }) => {
  return (
    <section className="py-20 bg-gradient-to-br from-slate-900 via-gray-900 to-slate-900 text-white">
      <div className="container mx-auto px-6">
        <div className="text-center mb-16">
          <h2 className="text-4xl lg:text-5xl font-bold mb-4">
            Academic <span className="bg-gradient-to-r from-blue-400 to-emerald-400 bg-clip-text text-transparent">Excellence</span>
          </h2>
          <p className="text-xl text-gray-400 max-w-2xl mx-auto">
            Building strong foundations in computer science, engineering, and data science
          </p>
        </div>

        <div className="max-w-4xl mx-auto">
          <div className="space-y-8">
            {data.education.map((edu, index) => (
              <Card 
                key={edu.id} 
                className="bg-gray-800/50 border-gray-700 backdrop-blur-sm hover:bg-gray-800/70 transition-all duration-500 transform hover:-translate-y-1 group"
                style={{ animationDelay: `${index * 200}ms` }}
              >
                <CardHeader>
                  <div className="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-4">
                    <div className="flex items-start space-x-4">
                      <div className="p-3 bg-gradient-to-r from-blue-600 to-emerald-600 rounded-xl group-hover:scale-110 transition-transform duration-300">
                        <GraduationCap className="w-8 h-8 text-white" />
                      </div>
                      
                      <div className="flex-1">
                        <CardTitle className="text-xl text-white mb-2 group-hover:text-blue-400 transition-colors duration-300">
                          {edu.degree}
                        </CardTitle>
                        
                        <div className="space-y-2">
                          <div className="flex items-center text-gray-300">
                            <Award className="w-4 h-4 mr-2" />
                            <span className="font-medium">{edu.institution}</span>
                          </div>
                          
                          <div className="flex flex-wrap gap-4 text-sm text-gray-400">
                            <div className="flex items-center">
                              <MapPin className="w-4 h-4 mr-1" />
                              {edu.location}
                            </div>
                            <div className="flex items-center">
                              <Calendar className="w-4 h-4 mr-1" />
                              {edu.duration}
                            </div>
                          </div>
                        </div>
                      </div>
                    </div>
                    
                    <div className="flex-shrink-0">
                      <Badge className="bg-gradient-to-r from-emerald-600 to-blue-600 text-white border-0 px-4 py-2 text-lg font-semibold">
                        {edu.gpa}
                      </Badge>
                    </div>
                  </div>
                </CardHeader>
                
                {edu.description && (
                  <CardContent>
                    <p className="text-gray-300 leading-relaxed">
                      {edu.description}
                    </p>
                  </CardContent>
                )}
              </Card>
            ))}
          </div>
        </div>

        {/* Certifications Section */}
        <div className="mt-20">
          <h3 className="text-3xl font-bold text-center mb-12">
            <span className="bg-gradient-to-r from-purple-400 to-pink-400 bg-clip-text text-transparent">Certifications & Awards</span>
          </h3>
          
          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
            {data.certifications.map((cert, index) => (
              <Card 
                key={cert.name} 
                className="bg-gray-800/30 border-gray-700 backdrop-blur-sm hover:bg-gray-800/50 transition-all duration-300 transform hover:scale-105 group"
                style={{ animationDelay: `${index * 100}ms` }}
              >
                <CardContent className="p-6 text-center">
                  <div className="w-12 h-12 bg-gradient-to-r from-purple-600 to-pink-600 rounded-full flex items-center justify-center mx-auto mb-4 group-hover:scale-110 transition-transform duration-300">
                    <Award className="w-6 h-6 text-white" />
                  </div>
                  
                  <h4 className="text-lg font-semibold text-white mb-2 group-hover:text-purple-400 transition-colors duration-300">
                    {cert.name}
                  </h4>
                  
                  <p className="text-sm text-gray-400 mb-1">{cert.institution}</p>
                  <p className="text-sm text-gray-500">{cert.year}</p>
                </CardContent>
              </Card>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
};

export default Education;