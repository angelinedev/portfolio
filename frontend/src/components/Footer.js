import React from 'react';
import { Heart, Mail, Linkedin, Github, ExternalLink, ArrowUp } from 'lucide-react';
import { Button } from './ui/button';

const Footer = ({ data }) => {
  const scrollToTop = () => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const currentYear = new Date().getFullYear();

  return (
    <footer className="bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900 text-white">
      <div className="container mx-auto px-6">
        {/* Main Footer Content */}
        <div className="py-16">
          <div className="grid lg:grid-cols-3 gap-12">
            {/* Brand Section */}
            <div className="space-y-6">
              <div className="flex items-center space-x-3">
                <div className="w-12 h-12 bg-gradient-to-r from-blue-600 to-emerald-600 rounded-xl flex items-center justify-center">
                  <span className="text-white font-bold text-lg">
                    {data.personal.name.split(' ').map(n => n[0]).join('')}
                  </span>
                </div>
                <div>
                  <h3 className="text-xl font-bold text-white">{data.personal.name}</h3>
                  <p className="text-gray-400 text-sm">{data.personal.title}</p>
                </div>
              </div>
              
              <p className="text-gray-300 leading-relaxed max-w-md">
                Building innovative digital experiences through code, creativity, and cutting-edge technology. 
                Let's create something amazing together.
              </p>
              
              {/* Social Links */}
              <div className="flex space-x-4">
                <a 
                  href={`https://${data.personal.linkedin}`}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="p-3 bg-gray-800/50 hover:bg-blue-600 rounded-xl transition-colors duration-300 group"
                >
                  <Linkedin className="w-5 h-5 group-hover:scale-110 transition-transform duration-300" />
                </a>
                <a 
                  href="#"
                  className="p-3 bg-gray-800/50 hover:bg-gray-700 rounded-xl transition-colors duration-300 group"
                >
                  <Github className="w-5 h-5 group-hover:scale-110 transition-transform duration-300" />
                </a>
                <a 
                  href={`mailto:${data.personal.email}`}
                  className="p-3 bg-gray-800/50 hover:bg-emerald-600 rounded-xl transition-colors duration-300 group"
                >
                  <Mail className="w-5 h-5 group-hover:scale-110 transition-transform duration-300" />
                </a>
              </div>
            </div>

            {/* Quick Links */}
            <div className="space-y-6">
              <h4 className="text-lg font-semibold text-white">Quick Links</h4>
              <div className="grid grid-cols-2 gap-4">
                <div className="space-y-3">
                  <a href="#skills" className="block text-gray-400 hover:text-blue-400 transition-colors duration-300">
                    Skills
                  </a>
                  <a href="#projects" className="block text-gray-400 hover:text-emerald-400 transition-colors duration-300">
                    Projects
                  </a>
                  <a href="#experience" className="block text-gray-400 hover:text-purple-400 transition-colors duration-300">
                    Experience
                  </a>
                </div>
                <div className="space-y-3">
                  <a href="#education" className="block text-gray-400 hover:text-pink-400 transition-colors duration-300">
                    Education
                  </a>
                  <a href="#contact" className="block text-gray-400 hover:text-orange-400 transition-colors duration-300">
                    Contact
                  </a>
                  <a href="#" className="block text-gray-400 hover:text-cyan-400 transition-colors duration-300">
                    Resume
                  </a>
                </div>
              </div>
            </div>

            {/* Contact Info */}
            <div className="space-y-6">
              <h4 className="text-lg font-semibold text-white">Get In Touch</h4>
              <div className="space-y-4">
                <div>
                  <p className="text-gray-400 text-sm">Email</p>
                  <a 
                    href={`mailto:${data.personal.email}`}
                    className="text-white hover:text-blue-400 transition-colors duration-300"
                  >
                    {data.personal.email}
                  </a>
                </div>
                
                <div>
                  <p className="text-gray-400 text-sm">Phone</p>
                  <a 
                    href={`tel:+91${data.personal.phone}`}
                    className="text-white hover:text-emerald-400 transition-colors duration-300"
                  >
                    +91 {data.personal.phone}
                  </a>
                </div>
                
                <div>
                  <p className="text-gray-400 text-sm">Location</p>
                  <p className="text-white">{data.personal.location}</p>
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Bottom Bar */}
        <div className="py-6 border-t border-gray-700">
          <div className="flex flex-col md:flex-row justify-between items-center space-y-4 md:space-y-0">
            <div className="flex items-center space-x-2 text-gray-400 text-sm">
              <span>© {currentYear} {data.personal.name}. Made with</span>
              <Heart className="w-4 h-4 text-red-500 animate-pulse" />
              <span>and lots of coffee.</span>
            </div>
            
            <div className="flex items-center space-x-4">
              <span className="text-gray-400 text-sm">Built with React & FastAPI</span>
              <Button
                onClick={scrollToTop}
                size="sm"
                className="bg-gray-800/50 hover:bg-gray-700 border-gray-600 text-gray-300 hover:text-white transition-all duration-300 transform hover:scale-105"
              >
                <ArrowUp className="w-4 h-4" />
              </Button>
            </div>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;