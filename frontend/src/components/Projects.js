import React, { useState } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { Button } from './ui/button';
import { Badge } from './ui/badge';
import { ExternalLink, Github, Globe, Gamepad2, Cloud, Filter } from 'lucide-react';

const categoryIcons = {
  web: Globe,
  cloud: Cloud,
  game: Gamepad2,
  all: Filter
};

const Projects = ({ data }) => {
  const [filter, setFilter] = useState('all');
  const [hoveredProject, setHoveredProject] = useState(null);
  
  const filteredProjects = filter === 'all' 
    ? data.projects 
    : data.projects.filter(project => project.category === filter);

  const categories = [
    { id: 'all', label: 'All Projects', icon: Filter },
    { id: 'web', label: 'Web Development', icon: Globe },
    { id: 'cloud', label: 'Cloud & DevOps', icon: Cloud },
    { id: 'game', label: 'Game Development', icon: Gamepad2 }
  ];

  return (
    <section className="py-20 bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900 text-white">
      <div className="container mx-auto px-6">
        <div className="text-center mb-16">
          <h2 className="text-4xl lg:text-5xl font-bold mb-4">
            Featured <span className="bg-gradient-to-r from-emerald-400 to-blue-400 bg-clip-text text-transparent">Projects</span>
          </h2>
          <p className="text-xl text-gray-400 max-w-2xl mx-auto">
            Showcasing diverse technical expertise across web development, cloud infrastructure, and game design
          </p>
        </div>

        {/* Category Filter */}
        <div className="flex flex-wrap justify-center gap-4 mb-12">
          {categories.map((category) => {
            const IconComponent = category.icon;
            return (
              <Button
                key={category.id}
                variant={filter === category.id ? "default" : "outline"}
                onClick={() => setFilter(category.id)}
                className={`group transition-all duration-300 ${
                  filter === category.id 
                    ? 'bg-gradient-to-r from-blue-600 to-emerald-600 border-0 shadow-lg' 
                    : 'border-gray-600 text-gray-300 hover:bg-white hover:text-gray-900'
                }`}
              >
                <IconComponent className="w-4 h-4 mr-2" />
                {category.label}
              </Button>
            );
          })}
        </div>

        {/* Projects Grid */}
        <div className="grid md:grid-cols-2 xl:grid-cols-3 gap-8">
          {filteredProjects.map((project, index) => (
            <Card 
              key={project.id}
              className={`bg-gray-800/50 border-gray-700 backdrop-blur-sm hover:bg-gray-800/70 transition-all duration-500 transform hover:-translate-y-2 hover:shadow-2xl group overflow-hidden`}
              onMouseEnter={() => setHoveredProject(project.id)}
              onMouseLeave={() => setHoveredProject(null)}
              style={{ animationDelay: `${index * 100}ms` }}
            >
              <CardHeader className="pb-4">
                <div className={`h-32 bg-gradient-to-r ${project.bgColor} rounded-lg mb-4 flex items-center justify-center relative overflow-hidden`}>
                  <div className={`absolute inset-0 bg-black/20 group-hover:bg-black/10 transition-all duration-300`}></div>
                  <div className="relative z-10">
                    {project.category === 'web' && <Globe className="w-12 h-12 text-white" />}
                    {project.category === 'cloud' && <Cloud className="w-12 h-12 text-white" />}
                    {project.category === 'game' && <Gamepad2 className="w-12 h-12 text-white" />}
                  </div>
                  
                  {hoveredProject === project.id && (
                    <div className="absolute inset-0 bg-black/50 flex items-center justify-center space-x-4 animate-fade-in">
                      <Button size="sm" className="bg-white/20 hover:bg-white/30 border-white/30">
                        <ExternalLink className="w-4 h-4" />
                      </Button>
                      <Button size="sm" className="bg-white/20 hover:bg-white/30 border-white/30">
                        <Github className="w-4 h-4" />
                      </Button>
                    </div>
                  )}
                </div>
                
                <CardTitle className="text-xl text-white mb-2 group-hover:text-blue-400 transition-colors duration-300">
                  {project.title}
                </CardTitle>
                
                <div className="flex items-center justify-between text-sm text-gray-400 mb-3">
                  <span>{project.institution}</span>
                  <span>{project.duration}</span>
                </div>
              </CardHeader>
              
              <CardContent className="pt-0">
                <p className="text-gray-300 mb-4 leading-relaxed">
                  {project.description}
                </p>
                
                <div className="space-y-4">
                  <div>
                    <h4 className="text-sm font-semibold text-white mb-2">Technologies</h4>
                    <div className="flex flex-wrap gap-2">
                      {project.technologies.map((tech) => (
                        <Badge key={tech} variant="secondary" className="bg-gray-700 text-gray-300 hover:bg-gray-600">
                          {tech}
                        </Badge>
                      ))}
                    </div>
                  </div>
                  
                  <div>
                    <h4 className="text-sm font-semibold text-white mb-2">Key Features</h4>
                    <ul className="text-sm text-gray-400 space-y-1">
                      {project.features.slice(0, 3).map((feature) => (
                        <li key={feature} className="flex items-center">
                          <span className="w-1.5 h-1.5 bg-emerald-400 rounded-full mr-2"></span>
                          {feature}
                        </li>
                      ))}
                    </ul>
                  </div>
                </div>
                
                <div className="flex space-x-3 mt-6">
                  <Button 
                    size="sm" 
                    className="flex-1 bg-gradient-to-r from-blue-600 to-emerald-600 hover:from-blue-700 hover:to-emerald-700"
                  >
                    <ExternalLink className="w-4 h-4 mr-2" />
                    View Project
                  </Button>
                  <Button 
                    size="sm" 
                    variant="outline" 
                    className="border-gray-600 text-gray-300 hover:bg-white hover:text-gray-900"
                  >
                    <Github className="w-4 h-4" />
                  </Button>
                </div>
              </CardContent>
            </Card>
          ))}
        </div>
      </div>
      
      <style jsx>{`
        @keyframes fade-in {
          from { opacity: 0; }
          to { opacity: 1; }
        }
        
        .animate-fade-in {
          animation: fade-in 0.3s ease-out;
        }
      `}</style>
    </section>
  );
};

export default Projects;