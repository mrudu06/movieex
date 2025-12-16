#include <iostream>
#include <string>

//movies.csv file format
/*
Film,
Genre,
Lead Studio,
Audience score %,
Profitability,
Rotten Tomatoes %,
Worldwide Gross,
Year
*/

using namespace std;

class Movie
{
    private:
        string title;
        string genre;
        string studio;
        int score;
        float profitability;
        int rtScore;
        float gross;
        int year;
    public:
        Movie(): title(""), genre(""), studio(""), score(0), profitability(0),
                 rtScore(0), gross(0), year(0)
        {
        
        }

        Movie(string line)
        {

        }


        void setTitle(string title)
        {
            this->title = title;
        }
        void setGenre(string genre) 
        {
            this->genre = genre;
        }

        void setStudio(string studio) 
        {
            this->studio = studio;
        }

        void setScore(int score) 
        {
            this->score = score;
        }

        void setProfitability(float profitability) 
        {
            this->profitability = profitability;
        }

        void setRTScore(int rtScore) 
        {
            this->rtScore = rtScore;
        }

        void setGross(float gross) 
        {
            this->gross = gross;
        }

        void setYear(int year) 
        {
            this->year = year;
        }


        string getTitle()
        {
            return title;
        }

        friend ostream& operator << (ostream& out,  Movie& m)
        {
            out <<  m.title << endl;
            return out;
        }
};

int main()
{
    Movie m;
    m.setTitle("F1");
    cout << "Movie: title:" << m.getTitle() << endl;
    cout  << m;
}