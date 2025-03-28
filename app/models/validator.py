from typing import Tuple, Optional
from textx import metamodel_from_str

def validate_summary(summary_text: str) -> Tuple[bool, Optional[dict], Optional[str]]:

    grammar = r'''
    Summary:
        "{" 
            "personal_info" ":" personal_info=PersonalInfo ","
            "summary" ":" summary=STRING
        "}";
    
    PersonalInfo:
        "{" 
            "full_name" ":" full_name=STRING "," 
            "email" ":" email=STRING "," 
            "phone" ":" phone=STRING "," 
            "location" ":" location=STRING "," 
            "linkedin" ":" linkedin=STRING "," 
            "portfolio" ":" portfolio=STRING
        "}";

    '''
    
    try:
        
        meta_model = metamodel_from_str(grammar)
        
     
        model = meta_model.model_from_str(summary_text)
        

        summary_dict = {
            "personal_info": {
                "full_name": model.personal_info.full_name,
                "email": model.personal_info.email,
                "phone": model.personal_info.phone,
                "location": model.personal_info.location,
                "linkedin": model.personal_info.linkedin,
                "portfolio": model.personal_info.portfolio,
            },
            "summary": model.summary,
        }
        
        
        return True, summary_dict, None

    except Exception as e:
        
        return False, None, str(e)
