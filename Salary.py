def salary(wd) :
	basic_salary = 533
	HRA = 266
	SB = 300
	SA = 66
	M_salary = (basic_salary+HRA+SB+SA)*wd
	return M_salary
print(salary(30))
print(salary(22)) 