import React from 'react';
import { ChevronDown, Github, Linkedin, Mail, MapPin } from 'lucide-react';
import { Button } from './ui/button';

const Hero = ({ data }) => {
  return (
    <section className="min-h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900 text-white flex items-center justify-center relative overflow-hidden">
      {/* Animated background elements */}
      <div className="absolute inset-0">
        <div className="absolute top-20 left-10 w-72 h-72 bg-blue-500/20 rounded-full blur-3xl animate-pulse"></div>
        <div className="absolute bottom-20 right-10 w-96 h-96 bg-emerald-500/20 rounded-full blur-3xl animate-pulse delay-1000"></div>
        <div className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 w-80 h-80 bg-pink-500/20 rounded-full blur-3xl animate-pulse delay-2000"></div>
      </div>

      <div className="container mx-auto px-6 relative z-10">
        <div className="grid lg:grid-cols-2 gap-12 items-center">
          {/* Left Content */}
          <div className="space-y-8">
            <div className="space-y-4">
              <div className="flex items-center space-x-2 text-emerald-400">
                <MapPin className="w-4 h-4" />
                <span className="text-sm font-medium">{data.personal.location}</span>
              </div>
              
              <h1 className="text-5xl lg:text-7xl font-bold leading-tight">
                <span className="bg-gradient-to-r from-blue-400 via-emerald-400 to-pink-400 bg-clip-text text-transparent">
                  {data.personal.name.split(' ')[0]}
                </span>
                <br />
                <span className="text-white">{data.personal.name.split(' ').slice(1).join(' ')}</span>
              </h1>
              
              <h2 className="text-xl lg:text-2xl text-gray-300 font-light">
                {data.personal.title}
              </h2>
              
              <p className="text-lg text-gray-400 max-w-xl leading-relaxed">
                {data.personal.summary}
              </p>
            </div>

            {/* CTA Buttons */}
            <div className="flex flex-wrap gap-4">
              <Button 
                size="lg" 
                className="bg-gradient-to-r from-blue-600 to-emerald-600 hover:from-blue-700 hover:to-emerald-700 text-white border-0 shadow-lg hover:shadow-xl transition-all duration-300 transform hover:scale-105"
              >
                <Mail className="w-4 h-4 mr-2" />
                Get In Touch
              </Button>
              
              <Button 
                variant="outline" 
                size="lg" 
                className="border-gray-600 text-gray-300 hover:bg-white hover:text-gray-900 transition-all duration-300"
              >
                View Projects
              </Button>
            </div>

            {/* Social Links */}
            <div className="flex space-x-6">
              <a 
                href={`https://${data.personal.linkedin}`} 
                target="_blank" 
                rel="noopener noreferrer"
                className="text-gray-400 hover:text-blue-400 transition-colors duration-300 transform hover:scale-110"
              >
                <Linkedin className="w-6 h-6" />
              </a>
              <a 
                href={`mailto:${data.personal.email}`}
                className="text-gray-400 hover:text-emerald-400 transition-colors duration-300 transform hover:scale-110"
              >
                <Mail className="w-6 h-6" />
              </a>
              <a 
                href="#"
                className="text-gray-400 hover:text-purple-400 transition-colors duration-300 transform hover:scale-110"
              >
                <Github className="w-6 h-6" />
              </a>
            </div>
          </div>

          {/* Right Content - Animated Skills Preview */}
          <div className="lg:flex justify-center hidden">
            <div className="relative">
              <div className="w-80 h-80 rounded-full border-2 border-gray-700 flex items-center justify-center relative">
                {/* Rotating skill icons */}
                <div className="absolute inset-0 animate-spin" style={{ animationDuration: '20s' }}>
                  {data.skills.slice(0, 6).map((skill, index) => {
                    const angle = (index * 60) * (Math.PI / 180);
                    const x = Math.cos(angle) * 120;
                    const y = Math.sin(angle) * 120;
                    return (
                      <div 
                        key={skill.category}
                        className="absolute w-12 h-12 bg-gradient-to-br from-blue-500 to-emerald-500 rounded-full flex items-center justify-center text-white font-bold text-sm"
                        style={{
                          transform: `translate(${x}px, ${y}px)`,
                          left: '50%',
                          top: '50%'
                        }}
                      >
                        {skill.category.charAt(0)}
                      </div>
                    );
                  })}
                </div>
                
                <div className="text-center">
                  <div className="text-3xl font-bold text-white mb-2">{data.skills.length}</div>
                  <div className="text-gray-400">Skill Areas</div>
                </div>
              </div>
            </div>
          </div>
        </div>
        
        {/* Scroll Indicator */}
        <div className="absolute bottom-8 left-1/2 transform -translate-x-1/2 animate-bounce">
          <ChevronDown className="w-6 h-6 text-gray-400" />
        </div>
      </div>
    </section>
  );
};

export default Hero;