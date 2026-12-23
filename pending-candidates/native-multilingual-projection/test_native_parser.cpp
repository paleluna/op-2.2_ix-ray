#include "tinyxml.h"
#include <filesystem>
#include <fstream>
#include <string>
#include <iostream>
#include <iterator>
#include <stdint.h>
namespace fs=std::filesystem;
// Match xrCore IReader::advance_term_string + r_string + IWriter::w_string.
static std::string preprocess(std::string const &raw){
    std::string out;
    for(size_t pos=0;pos<raw.size();){
      size_t start=pos;
      do { ++pos; } while(pos<raw.size() && raw[pos]!='\r' && raw[pos]!='\n');
      auto len=pos-start;
      if(len>=4095) throw std::runtime_error("too long line");
      auto row=raw.substr(start,len);
      auto d=row.find_first_not_of(" \t");
      if(d!=std::string::npos && row[d]=='#' && row.find("#include",d)!=std::string::npos) throw std::runtime_error("directive found");
      while(pos<raw.size() && (raw[pos]=='\r'||raw[pos]=='\n')) ++pos;
      out+=row+"\r\n";
    }
    return out;
}
static void record(std::ofstream& sink,std::string const& k){
    uint32_t len=(uint32_t)k.size();sink.write((char*)&len,sizeof len);sink.write(k.data(),len);
}
int wmain(int argc, wchar_t** argv){
    if(argc!=3)return 1;
    std::ofstream output(fs::path(argv[2]),std::ios::binary);
    size_t files=0,rows=0;
    for(auto const& entry:fs::directory_iterator(argv[1])){
        if(entry.path().extension()!=L".xml")continue;
        std::ifstream in(entry.path(),std::ios::binary);
        std::string raw((std::istreambuf_iterator<char>(in)),{}),pre=preprocess(raw);
        tinyxml2::XMLDocument baseDoc; baseDoc.Parse(pre.c_str());
        if(baseDoc.Error()){std::cerr<<entry.path()<<": "<<baseDoc.ErrorStr()<<"\n";return 2;}
        tinyxml2::XMLPrinter printer; baseDoc.Print(&printer);
        tinyxml2::XMLDocument doc; doc.Parse(printer.CStr());
        if(doc.Error()){std::cerr<<entry.path()<<": "<<doc.ErrorStr()<<"\n";return 3;}
        auto root=doc.FirstChildElement("string_table"); if(!root)return 4;
        for(auto n=root->FirstChildElement("string");n;n=n->NextSiblingElement("string")){
            auto k=n->Attribute("id");auto node=n->FirstChildElement("text");
            // exact CXml::Read uses FirstChild->ToText()->Value.
            if(!k||!*k||!node||!node->FirstChild()||!node->FirstChild()->ToText()){std::cerr<<entry.path()<<": missing text "<<(k?k:"<id>")<<"\n";return 5;}
            auto v=node->FirstChild()->ToText()->Value(); if(!v||!*v)return 6;
            record(output,k);record(output,v); ++rows;
        }
        ++files;
    }
    if(!output)return 7;
    std::cout<<"EXACT TINYXML2 double parse pass files="<<files<<" rows="<<rows<<"\n";
    return 0;
}
