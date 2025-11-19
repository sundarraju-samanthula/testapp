from django.shortcuts import render
from . import cgcc, pcom

# Create your views here.
def solve(request):
  output_text = ""
  if request.method == "POST":
    input_text = request.POST.get("text_input", "")
    selected_mode = request.POST.get("mode", "C")
    if selected_mode=="C":
      output = cgcc.run_c_code(input_text)
    elif selected_mode == "Python":
      output = pcom.run_python_code(input_text)
    elif selected_mode=="Java":
      pass
    #else:
    #  output = cgcc.run_c_code(input_text)
    return render(request, "solve/solve.html", {"text_input": input_text,"output_text": output, "selected_mode": selected_mode})    
  return render(request, "solve/solve.html")